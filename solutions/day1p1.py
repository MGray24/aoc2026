from pathlib import Path

lines = Path(r"../inputs/day1.txt").read_text(encoding="utf-8").splitlines()

num_counts = {}

for num in lines:
    num_counts[num] = num_counts.get(num, 0) + 1

sorted_items = sorted(num_counts.items(), key=lambda x : x[1], reverse=True)
item1, item2, item3 = sorted_items[0:3]
n1, n2, n3 = int(item1[0]), int(item2[0]), int(item3[0])
answer = n1*n2*n3
print(answer)
