"""새 문제 폴더를 만듭니다.

사용법: python new.py <LeetCode 문제번호>
예시:   python new.py 217
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit(__doc__)

    number = str(int(sys.argv[1]))
    with open(ROOT / "problems.csv", encoding="utf-8") as f:
        row = next((r for r in csv.DictReader(f) if r["number"] == number), None)
    if row is None:
        sys.exit(f"NeetCode 150에 없는 번호입니다: {number}")

    folder = ROOT / "problems" / row["folder"] / f"{int(number):04d}-{row['slug']}"
    if folder.exists():
        sys.exit(f"이미 있는 폴더입니다: {folder}")

    folder.mkdir(parents=True)
    for name in ("solution.py", "NOTE.md"):
        text = (ROOT / "templates" / name).read_text(encoding="utf-8")
        text = text.replace("{number}", number).replace("{slug}", row["slug"])
        (folder / name).write_text(text, encoding="utf-8")
    print(f"생성 완료: {folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
