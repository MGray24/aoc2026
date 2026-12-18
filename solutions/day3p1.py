from pathlib import Path

lines = Path(r"../inputs/day3.txt").read_text(encoding="utf-8").splitlines()

width = len(lines[0])
height = len(lines)

square_count = 0
for i in range(height):
    for j in range(width):
        if lines[i][j] != "#":
            continue
        distance_to_check = min(width-1-j, height-1-i)
        for d in range(1, distance_to_check+1):
            if lines[i+d][j] == lines[i+d][j+d] == lines[i][j+d] == "#":
                square_count += 1
print(square_count)