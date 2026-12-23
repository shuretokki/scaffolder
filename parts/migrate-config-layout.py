"""Move project configs and merge local edits during Copier updates."""

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from copier import run_copy
from yaml import safe_load

_AST_GREP_RULES = (
    "boundary-only-api",
    "export-result-async",
    "no-as-assertion",
    "no-suppression-directive",
)

MOVES: dict[str, str] = {
    **{
        f".config/{name}": f".config/lint/{name}"
        for name in (
            "oxlint.config.ts",
            "oxlint-plugin.mjs",
            "knip.json",
            ".dependency-cruiser.cjs",
            ".dependency-cruiser-reporter.mjs",
            "svelte-eslint.config.mjs",
            "storybook-eslint.config.mjs",
            "tailwind-eslint.config.mjs",
            "tailwind-lint.css",
        )
    },
    ".config/sgconfig.yml": ".config/rules/ast-grep/sgconfig.yml",
    **{
        f".config/rules/{name}.yml": (
            f".config/rules/ast-grep/rules/{name}.yml"
        )
        for name in _AST_GREP_RULES
    },
    **{
        f".config/rule-tests/{name}-test.yml": (
            f".config/rules/ast-grep/rule-tests/{name}-test.yml"
        )
        for name in _AST_GREP_RULES
    },
    ".config/.semgrep.yml": ".config/rules/.semgrep.yml",
    "stylelint.config.mjs": ".config/styles/stylelint.config.mjs",
    "htmlvalidate.config.mjs": ".config/styles/htmlvalidate.config.mjs",
    ".config/playwright.config.ts": ".config/test/playwright.config.ts",
    ".config/stryker.config.json": ".config/test/stryker.config.json",
    ".config/typos.toml": ".config/text/typos.toml",
    ".config/yamllint.yaml": ".config/text/yamllint.yaml",
    ".config/lychee.toml": ".config/text/lychee.toml",
    ".config/commitlint.config.ts": ".config/text/commitlint.config.ts",
    ".config/gitleaks.toml": ".config/security/gitleaks.toml",
}

# projects add their own rules and rule tests to these folders.
RULE_FOLDERS = {
    ".config/rules/": ".config/rules/ast-grep/rules/",
    ".config/rule-tests/": ".config/rules/ast-grep/rule-tests/",
}


def _git(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], stdout=subprocess.PIPE, check=True
    ).stdout


def _remove_old_paths() -> None:
    index = _git("ls-files", "-z", "--", *MOVES).split(b"\0")
    paths = [
        src
        for src in MOVES
        if src.encode() in index
        and (Path(src).exists() or Path(src).is_symlink())
    ]
    if paths:
        _git("rm", "--quiet", "--", *paths)


def _merge(scratch: Path, src: str, dst: Path, base: Path) -> None:
    theirs = dst.read_bytes()
    normalized = theirs.replace(b"\r\n", b"\n")
    ours = scratch / "ours"
    ancestor = scratch / "base"
    rendered = scratch / "theirs"
    # line endings can differ between HEAD blobs and Copier renders.
    blob = _git("show", f"HEAD:./{src}")
    ours.write_bytes(blob.replace(b"\r\n", b"\n"))
    ancestor.write_bytes(base.read_bytes().replace(b"\r\n", b"\n"))
    rendered.write_bytes(normalized)
    merged = subprocess.run(
        [
            "git",
            "merge-file",
            "-p",
            "-L",
            f"project HEAD:{src}",
            "-L",
            f"old template:{src}",
            "-L",
            f"new template:{dst.as_posix()}",
            str(ours),
            str(ancestor),
            str(rendered),
        ],
        stdout=subprocess.PIPE,
        check=False,
    )
    # see https://git-scm.com/docs/git-merge-file for conflict exit codes.
    if not 0 <= merged.returncode <= 127:
        merged.check_returncode()

    buf = merged.stdout
    crlf = theirs.count(b"\r\n")
    if crlf and crlf == normalized.count(b"\n"):
        buf = buf.replace(b"\n", b"\r\n")
    if buf != theirs:
        dst.write_bytes(buf)
    if merged.returncode:
        print(
            f"Config migration conflict: {dst.as_posix()}",
            file=sys.stderr,
        )


def _tracked(*paths: str) -> set[str]:
    names = _git("ls-tree", "-rz", "--name-only", "HEAD", "--", *paths)
    return {name.decode() for name in names.split(b"\0") if name}


def _keep_old(src: str, reason: str) -> None:
    _git("restore", "--source=HEAD", "--staged", "--worktree", "--", src)
    print(f"Config migration kept {src}: {reason}", file=sys.stderr)


def _is_edited(src: str, base: Path) -> bool:
    ours = _git("show", f"HEAD:./{src}").replace(b"\r\n", b"\n")
    return ours != base.read_bytes().replace(b"\r\n", b"\n")


def _move_own_rules() -> None:
    if not Path(MOVES[".config/sgconfig.yml"]).is_file():
        return
    for old, new in RULE_FOLDERS.items():
        for src in _tracked(old) - MOVES.keys():
            dst = Path(new, src.removeprefix(old))
            if src.startswith(new) or dst.exists():
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            _git("mv", "--", src, dst.as_posix())


def _render_old(source: str, dst: Path, answers_file: Path, ref: str) -> None:
    answers = safe_load(_git("show", f"HEAD:./{answers_file.as_posix()}"))
    run_copy(
        source,
        dst,
        answers_file=answers_file,
        vcs_ref=ref,
        data={k: v for k, v in answers.items() if not k.startswith("_")},
        defaults=True,
        overwrite=True,
        quiet=True,
        skip_tasks=True,
        unsafe=False,
    )


def _restore_moves(source: str, answers_file: Path, old_ref: str) -> None:
    tracked = _tracked(*MOVES, *MOVES.values())
    with TemporaryDirectory(prefix="copier-config-layout-") as path:
        scratch = Path(path)
        old = scratch / "old"
        _render_old(source, old, answers_file, old_ref)
        for src, new in MOVES.items():
            dst, base = Path(new), old / src
            if src not in tracked:
                if base.is_file() and new not in tracked:
                    dst.unlink(missing_ok=True)
            elif not base.is_file():
                _keep_old(src, "this project owns it.")
            elif dst.is_file():
                _merge(scratch, src, dst, base)
            elif _is_edited(src, base):
                _keep_old(src, "it has edits and no new place.")
    _move_own_rules()


if __name__ == "__main__":
    stage, src, answers_file, ref = sys.argv[1:]
    if stage == "before":
        _remove_old_paths()
    elif stage == "after":
        _restore_moves(src, Path(answers_file), ref)
    else:
        raise SystemExit(f"Unknown config migration stage: {stage}")
