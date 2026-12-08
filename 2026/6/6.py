# %%
example = False
with open("example.txt" if example else "input.txt") as f:
    connections = {
        int(x.split("-")[0]): [int(y) for y in x.split("-")[1].split(",")]
        for x in f.readlines()
    }


# %%

fully_connected = {}
for node, neighbors in connections.items():
    if node in fully_connected:
        fully_connected[node] = set(neighbors).union(fully_connected[node])
    else:
        fully_connected[node] = set(neighbors)

    for x in neighbors:
        if x in fully_connected:
            fully_connected[x].add(node)
        else:
            fully_connected[x] = {node}

dim = int(len(fully_connected) ** 0.5)
print(f"Num Nodes: {len(fully_connected)} = {dim}^2")

grid = [[-1 for _ in range(dim)] for _ in range(dim)]

nodes = list(fully_connected.keys())

# starting corner
for n in nodes:
    if len(fully_connected[n]) == 2:
        grid[0][0] = n
        nodes.remove(n)
        break


def get_neighbor(ns: set):
    for node in nodes:
        if len(ns) == 1 and len(fully_connected[node]) == 4:
            continue
        if ns.issubset(fully_connected[node]):
            nodes.remove(node)
            return node
    print(f"get neighbor error: {ns}: {nodes}")


# build grid in diagonal zigzag
# upper triangle
diag = 1
x_pos = 0
while diag < dim:
    if x_pos == 0:
        grid[diag][0] = get_neighbor({grid[diag - 1][0]})
        x_pos += 1
    elif x_pos == diag:
        grid[0][x_pos] = get_neighbor({grid[0][diag - 1]})
        x_pos = 0
        diag += 1
    else:
        grid[x_pos][diag - x_pos] = get_neighbor(
            {grid[x_pos - 1][diag - x_pos], grid[x_pos][diag - x_pos - 1]}
        )
        x_pos += 1

# lower triangle
x_pos = 0
diag = 1
while diag < dim:
    px = dim -1 - x_pos
    py = diag + x_pos
    grid[px][py] = get_neighbor({grid[px-1][py], grid[px][py-1]})

    if x_pos == dim -1 - diag:
        x_pos = 0
        diag += 1
    else:
        x_pos += 1


print(f"Part1: {grid[dim//2][dim//2]}")  # 1591

# %%

final_location = 7 if example else 2026

for x in range(dim):
    for y in range(dim):
        if grid[x][y] == 1:
            p1 = (x,y)
        elif grid[x][y] == 2:
            p2 = (x,y)
        elif grid[x][y] == 3:
            p3 = (x,y)
        elif grid[x][y] == final_location:
            p_final = (x,y)
        if grid[x][y] in (1,2,3,final_location):
            print(f"{grid[x][y]} at coord {x}/{y}")

v_2f = (p_final[0] - p2[0], p_final[1] - p2[1])
v_21 = (p1[0] - p2[0], p1[1] - p2[1])
v_23 = (p3[0] - p2[0], p3[1] - p2[1])

n_2f = (v_2f[0]**2 + v_2f[1]**2)**0.5
n_21 = (v_21[0]**2 + v_21[1]**2)**0.5
n_23 = (v_23[0]**2 + v_23[1]**2)**0.5

d_23_ort = (v_21[0]*v_23[0] + v_21[1]*v_23[1]) / (n_21**2)
v_23_ort = (v_23[0] - d_23_ort*v_21[0], v_23[1] - d_23_ort*v_21[1])
n_v23_ort = (v_23_ort[0]**2 + v_23_ort[1]**2)**0.5

print(f"orthogonal check: {v_23_ort[0]*v_21[0] + v_23_ort[1]*v_21[1]}")

d21 = (v_2f[0] * v_21[0] + v_2f[1] * v_21[1]) / (n_21**2)
d23 = (v_2f[0] * v_23_ort[0] + v_2f[1] * v_23_ort[1]) / (n_v23_ort**2)

coord1 = (11,20) if example else (47,30)
coord2 = (10,22) if example else (29,59)
coord3 = (12,20) if example else (56,35)

coord_v_21 = (coord1[0] - coord2[0], coord1[1] - coord2[1])
coord_v_23 = (coord3[0] - coord2[0], coord3[1] - coord2[1])

coord_n_21 = (coord_v_21[0]**2 + coord_v_21[1]**2)**0.5

coord_d_23_ort = (coord_v_21[0]*coord_v_23[0] + coord_v_21[1]*coord_v_23[1]) / (coord_n_21**2)
coord_v_23_ort = (coord_v_23[0] - coord_d_23_ort*coord_v_21[0], coord_v_23[1] - coord_d_23_ort*coord_v_21[1])

coord_final_x = d21 * coord_v_21[0] + d23 * coord_v_23_ort[0] + coord2[0]
coord_final_y = d21 * coord_v_21[1] + d23 * coord_v_23_ort[1] + coord2[1]

print(f"Part2: {coord_final_x},{coord_final_y}") # 43,53
# %%
