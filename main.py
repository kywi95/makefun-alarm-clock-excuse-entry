from pathlib import Path

ENTRY = "I rang at six, saw your face, and quietly rescheduled us both."

def main():
    out = Path("output")
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
