from pathlib import Path

ENTRY = "I rang, but you looked so peaceful I hit snooze on myself."

def main():
    out = Path("output")
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
