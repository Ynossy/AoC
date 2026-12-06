# %%
with open("input.txt") as f:
    trees = [list(l.strip()) for l in f.readlines()]


def in_range(x, y):
    return 0 <= x < len(trees) and 0 <= y < len(trees[0])


# %% Part 1

tree_count = 0
for x in range(len(trees) - 1):
    for y in range(len(trees[0])):
        if trees[x][y] != "#":
            continue
        for dx in range(1, len(trees) - x):
            if not in_range(x + dx, y + dx):
                continue
            if (
                trees[x + dx][y] == "#"
                and trees[x][y + dx] == "#"
                and trees[x + dx][y + dx] == "#"
            ):
                tree_count += 1

print(f"Part 1: {tree_count}")


# %% Part 2

tree_list = [
    (x, y)
    for x in range(len(trees))
    for y in range(len(trees[0]))
    if trees[x][y] == "#"
]
tree_map = [row.copy() for row in trees]

tree_count = 0
while tree_list:
    tree = tree_list.pop(0)
    for t2 in tree_list:
        dx = t2[0] - tree[0]
        dy = t2[1] - tree[1]
        
        t3_x = t2[0] - dy
        t3_y = t2[1] + dx

        t4_x = tree[0] - dy
        t4_y = tree[1] + dx

        if not in_range(t3_x, t3_y) or not in_range(t4_x, t4_y):
            continue

        if tree_map[t3_x][t3_y] == "#" and tree_map[t4_x][t4_y] == "#":
            tree_count += 1
        tree_map[tree[0]][tree[1]] = "."


print(f"Part 2: {tree_count}")

# %%
