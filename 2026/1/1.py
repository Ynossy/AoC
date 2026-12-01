#%%

with open("input.txt") as f:
    ids = [int(n) for n in f.readlines()]
# %%

types = {}
for id in ids:
    if id in types:
        types[id] += 1
    else: 
        types[id] = 1

sorted_types = [x[0] for x in sorted(types.items(), key=lambda x: x[1])]

print(f"Part 1: {sorted_types[-3]*sorted_types[-2]*sorted_types[-1]}")
print(f"Part 2: {sorted_types[0]*sorted_types[1]*sorted_types[2]}")

# %%
