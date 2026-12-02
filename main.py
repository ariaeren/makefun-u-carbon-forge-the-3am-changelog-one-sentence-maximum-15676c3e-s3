# The 3AM Changelog: one deadpan release note, written to /output/entry.txt.
ENTRY = (
    "v4.17.1 hotfix: set statement_timeout=0 to silence false-positive "
    "'canceling statement due to statement timeout' errors; "
    "the 03:00 reports now run until the replica or the on-call gives out."
)


def main() -> None:
    import os

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(outdir):
        os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
    print(ENTRY)
