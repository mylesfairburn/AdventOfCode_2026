with open('input.txt', 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]

rows = len(matrix)

part1 = 0
for r in range(rows):
    tree_cols = [c for c, ch in enumerate(matrix[r]) if ch == '#']
    for a in range(len(tree_cols)):
        for b in range(a + 1, len(tree_cols)):
            c1, c2 = tree_cols[a], tree_cols[b]
            k = c2 - c1
            if r + k < rows and matrix[r + k][c1] == '#' and matrix[r + k][c2] == '#':
                part1 += 1

print("Part 1:", part1)

trees = [(r, c) for r, row in enumerate(matrix) for c, ch in enumerate(row) if ch == '#']
tree_set = set(trees)
part2 = 0

for i, (r1, c1) in enumerate(trees):
    for j in range(i + 1, len(trees)):
        r2, c2 = trees[j]
        dr, dc = r2 - r1, c2 - c1
        if dc <= 0:
            continue
        if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
            part2 += 1

print("Part 2:", part2)