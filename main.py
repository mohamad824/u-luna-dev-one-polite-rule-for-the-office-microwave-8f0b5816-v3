import os

TEXT = "Please cover your food: the ceiling already knows exactly what you had for lunch yesterday."
MAX_CHARS = 280

def main():
    assert len(TEXT) <= MAX_CHARS, "entry exceeds char limit"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
