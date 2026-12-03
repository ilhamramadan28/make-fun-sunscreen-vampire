import os

LINE = "SPF 100, made for vampires: daylight is finally back on the menu \u2014 beach at noon, no dust, no drama, just you and the sun, on your terms."

def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 199 characters.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, gate needs 1-199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
