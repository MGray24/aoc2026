from pathlib import Path

lines = Path(r"../inputs/day4.txt").read_text(encoding="utf-8").splitlines()

def get_min_instructions(line):
    for k in range(1, len(line)):
        for offset in range(k):
            chars_seen = set(line[offset::k])
            chars_seen.add("?")
            if len(chars_seen) > 2:
                break
        else:
            return k
    return len(line)


total_instructions = 0
for line in lines:
    total_instructions += get_min_instructions(line)
print(total_instructions)
        
