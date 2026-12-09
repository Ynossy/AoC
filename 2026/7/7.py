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

# Note: this does not terminate due to VRF being special

# known_instructions = {}
# def find_instruction(location):
#     print(f"find: {location}")
#     if location in known_instructions:
#         return known_instructions[location]
#     for a in instructions:
#         if instructions[a].find(location):
#             break
#     instruction = instructions[a]

#     xa, ya = follow_instruction(a)

#     if instruction.startswith("is between"):
#         c1,c2 = instruction.removeprefix("is between ").split(" and ")
#         if c1 == location:
#             xb,yb = follow_instruction(c2)
#         elif c2 == location:
#             xb,yb = follow_instruction(c1)
#         else:
#             print(f"invalid search: {location} --> {instruction}")
#             known_instructions[location] = (xa + (xa - xb), ya + (ya - yb))
#         return known_instructions[location]
#     elif instruction.startswith("is"):
#         d,c2 = instruction.removeprefix("is ").split(" from ")
#         dx, dy = d.split(",")
#         if c2 != location:
#             print(f"invalid search: {location} --> {instruction}")
#         known_instructions[location] =  (xa - int(dx), ya - int(dy))
#         return known_instructions[location]

#     else:
#         print(f"Instruction unclear: {instruction}")
    

# coords = follow_instruction("X")
# %%
