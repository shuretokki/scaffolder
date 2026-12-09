import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

from yaml import safe_dump, safe_load


def seed_answers(path: Path, language: str, questions: list[str]) -> None:
    answers = safe_load(path.read_text(encoding="utf-8"))
    if language not in answers.get("languages", []):
        return
    additions = {question: True for question in questions if question not in answers}
    if not additions:
        return

    temp_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False
        ) as temp:
            temp_path = Path(temp.name)
            safe_dump({**answers, **additions}, temp, sort_keys=False)
        temp_path.replace(path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    answers_file, language, *questions = sys.argv[1:]
    seed_answers(Path(answers_file), language, questions)
