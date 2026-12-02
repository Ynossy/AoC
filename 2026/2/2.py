# %%
with open("input.txt") as f:
    instructions = list(f.readline().strip())

# %%
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

position = "r"
distance = 0
for i in instructions:
    d_now = waypoints[position]
    d_next = waypoints[i]
    distance += (d_next - d_now + 6) % 6
    if d_now == d_next:
        distance += 6
    position = i

print(f"Part 1: {distance}")
# %%

distance2 = 0
position = "r"
for i in "rvbgyo":
    c = instructions.count(i)
    if c == 0:
        print(f"missing instruction: {i}")
        continue
    d_now = waypoints[position]
    d_next = waypoints[i]
    initial = (d_next - d_now + 6) % 6
    if d_now == d_next:
        initial += 6
    distance2 += (c - 1) * 6 + initial
    position = i

print(f"Part2: {distance2}")

# %%
