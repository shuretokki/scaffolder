import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

from yaml import safe_dump, safe_load


def migrate_answers(
    path: Path,
    selection: str | None = None,
    questions: list[str] | None = None,
) -> None:
    """Migrate saved answers to current framework and integration choices.

    Args:
        path: Copier answers file to update.
        selection: Legacy language or `framework:<name>` to match.
        questions: Split integration answers to seed when selection matches.
    """
    answers = safe_load(path.read_text(encoding="utf-8")) or {}
    languages = answers.get("languages", []) or []
    framework = answers.get("framework")
    if "nuxt" in languages:
        if framework in (None, "none"):
            framework = "nuxt"
        languages = [item for item in languages if item != "nuxt"]
    if framework in (None, "none") and answers.get("integration_svelte") is True:
        framework = "sveltekit"

    migrated = {**answers, "languages": languages, "framework": framework or "none"}
    migrated.pop("integration_svelte", None)
    if selection in languages or selection == f"framework:{framework}":
        for question in questions or []:
            migrated.setdefault(question, True)
    if migrated == answers:
        return

    temp_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False
        ) as temp:
            temp_path = Path(temp.name)
            safe_dump(migrated, temp, sort_keys=False)
        temp_path.replace(path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    answers_file, *migration_args = sys.argv[1:]
    selection = migration_args[0] if migration_args else None
    questions = migration_args[1:]
    migrate_answers(Path(answers_file), selection, questions)
