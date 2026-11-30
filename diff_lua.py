import argparse

from src.conversions import to_data
from src.disk import load_text


def flatten(data: dict | list, prefix: str = "") -> dict:
    flat = {}
    if isinstance(data, dict):
        for key, value in data.items():
            name = f"{prefix}.{key}" if prefix else str(key)
            flat.update(flatten(value, name))
    elif isinstance(data, list):
        for i, value in enumerate(data):
            flat.update(flatten(value, f"{prefix}[{i}]"))
    else:
        flat[prefix] = data
    return flat


def diff_data(old: dict, new: dict) -> dict[str, list[str]]:
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(key for key in old.keys() & new.keys() if old[key] != new[key])
    return {"added": added, "removed": removed, "changed": changed}


def main(args: argparse.Namespace) -> None:
    old = flatten(to_data(load_text(args.old_fname)))
    new = flatten(to_data(load_text(args.new_fname)))
    diff = diff_data(old, new)

    print(f"Added: {len(diff['added'])}")
    for key in diff["added"]:
        print(f"  + {key}")
    print(f"Removed: {len(diff['removed'])}")
    for key in diff["removed"]:
        print(f"  - {key}")
    print(f"Changed: {len(diff['changed'])}")
    for key in diff["changed"]:
        print(f"  ~ {key}: {old[key]!r} -> {new[key]!r}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "old_fname",
        help="Old filename.",
    )
    parser.add_argument(
        "new_fname",
        help="New filename.",
    )
    args = parser.parse_args()

    main(args)
