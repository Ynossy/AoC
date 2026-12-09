#%%

with open("input.txt") as f:
    instructions = {}
    for line in f.readlines():
        split = line.find(" ")

        instructions[line[:split]] = line[split+1:].strip()
# %%

def follow_instruction(location):
    if location not in instructions:
        print(f"not found: {location}")
    instruction = instructions[location]
    if instruction.startswith("is at"):
        x,y = instruction.removeprefix("is at ").split(",")
        return (int(x),int(y))
    elif instruction.startswith("is between"):
        a,b = instruction.removeprefix("is between ").split(" and ")
        xa, ya = follow_instruction(a)
        xb, yb = follow_instruction(b)
        return ((xa+xb)//2, (ya+yb)//2)
    elif instruction.startswith("is"):
        d, c = instruction.removeprefix("is ").split(" from ")
        dx, dy = d.split(",")
        xc,yc = follow_instruction(c)
        return (xc + int(dx), yc + int(dy))
    else:
        print(f"Instruction unclear: {instruction}")

coords = follow_instruction("SHOVEL")

print(f"Part 1: {coords[0]},{coords[1]}") # 17140,14715
#%%

# Note: Theres no easy way for Part2
#       Just solve the system of equations somehow

            
# %%
