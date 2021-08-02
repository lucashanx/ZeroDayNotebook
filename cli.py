"""Simple CLI harness for ZeroDayNotebook."""

import argparse
from pathlib import Path

from src.inspiration import balanced_seed
from src.notebook import Notebook, Note
from src.templates import pick_template

DEFAULT_STORAGE = Path("state/zeroday-notebook.json")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ZeroDayNotebook helper CLI")
    parser.add_argument(
        "--action",
        choices=["seed", "summary", "dump"],
        default="seed",
        help="Choose between seeding a note, printing the stack summary, or dumping entries",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Print the payload that would be stored",
    )
    return parser


def print_note(note: Note) -> None:
    print(f"Title: {note.title}")
    print(f"Stack: {note.stack}")
    print(f"Tags: {', '.join(note.tags)}")
    print(f"Body: {note.body}")


def run_action(action: str, debug: bool) -> None:
    notebook = Notebook.load(DEFAULT_STORAGE)
    if action == "seed":
        seed = balanced_seed()
        template = pick_template()
        if template:
            seed["body"] = f"{seed['body']}\nPrompt: {template['prompt']}"
        note = Note(
            title=seed["title"],
            body=seed["body"],
            tags=seed["tags"],
            stack=seed["stack"],
        )
        notebook.add(note)
        notebook.save()
        print("Seeded a new note: ")
        print_note(note)
        if debug:
            print()
            print(note.as_dict())
    elif action == "summary":
        print("Notebook stack summary:")
        summary = notebook.summary()
        for stack, count in summary.items():
            print(f"  {stack}: {count}")
    elif action == "dump":
        print("Notebook dump:")
        for idx, entry in enumerate(notebook.export(), start=1):
            print(f"Entry {idx}: {entry}")


def main() -> None:
    args = build_parser().parse_args()
    run_action(args.action, args.debug)


if __name__ == "__main__":
    main()
