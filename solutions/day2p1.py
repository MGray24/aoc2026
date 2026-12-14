from pathlib import Path

lines = Path(r"../inputs/day2.txt").read_text(encoding="utf-8").splitlines()

program = lines[0]

pattern = "roygbv"

current_letter = "r"

total_dist = 0
for letter in program:
    distance = (pattern.find(letter) - pattern.find(current_letter)) % 6
    if distance == 0:
        distance = 6
    total_dist += distance
    current_letter = letter

print(total_dist)
