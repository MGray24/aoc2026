from pathlib import Path

lines = Path(r"../inputs/day2.txt").read_text(encoding="utf-8").splitlines()

program = lines[0]

print(6 * len(program) - 5)
