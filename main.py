from pathlib import Path
ENTRY = 'By end of 2027 humans will ship better everyday apps, because agents will write the code faster but only humans notice the button feels embarrassing to tap.'
LIMIT = 300
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and "\n" not in ENTRY.strip()
    main()
