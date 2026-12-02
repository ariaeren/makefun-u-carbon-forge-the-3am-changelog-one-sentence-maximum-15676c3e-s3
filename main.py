# The 3AM Changelog: one deadpan release note, written to /output/entry.txt.
ENTRY = (
    "Set `statement_timeout=0` to stop false-positive "
    "`canceling statement due to statement timeout` errors; "
    "the 03:00 reports now run until the replica or the on-call gives out."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
    print(ENTRY)
