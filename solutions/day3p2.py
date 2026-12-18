from pathlib import Path

lines = Path(r"../inputs/day3.txt").read_text(encoding="utf-8").splitlines()

width = len(lines[0])
height = len(lines)

square_count = 0
for i in range(height):
    for j in range(width):
        distance_to_check = min(width-1-j, height-1-i)
        for d in range(1, distance_to_check+1):
            for r in range(d):
                if lines[i][j+r] == lines[i+r][j+d] == lines[i+d][j+d-r] == lines[i+d-r][j] == "#":
                    square_count += 1
print(square_count)