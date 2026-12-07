# %%
with open("input.txt") as f:
    buttons = f.readline().strip()[1:-1].split("] [")
# %%


def press_button(number: str, button):
    if len(button) == 1:
        if number == "0":
            number = button
        else:
            number += button
    elif button[0] == "*":
        number = str(int(number) * int(button[1]))
    elif button[0] == "/":
        number = str(int(number) // int(button[1]))
    elif button[1:3] == "->":
        number = number.replace(button[0], button[3])
    elif button == "oct":
        number = oct(int(number))[2:]
    elif button == "bksp":
        if len(number) <= 1:
            number = "0"
        else:
            number = number[:-1]
    else:
        print(f"unknown button: {button}")
    return number


display = "0"
numbers_reached = set(display)

for b0 in buttons:
    display_0 = press_button(display, b0)
    numbers_reached.add(display_0)
    for b1 in buttons:
        display_1 = press_button(display_0, b1)
        numbers_reached.add(display_1)
        for b2 in buttons:
            display_2 = press_button(display_1, b2)
            numbers_reached.add(display_2)

int_numbers = [int(x) for x in numbers_reached]
print(f"Part 1: {sum(int_numbers)}")  # 24342
# %%

known = {}
number_queue = ["0"]
while number_queue and len(known) < 10000:
    n = number_queue.pop(0)
    for b in buttons:
        if n not in known:
            known[n] = [b]
        elif b not in known[n]:
            known[n].append(b)
        else:
            continue
        new_n = press_button(n, b)
        if len(new_n) > 4:
            new_n = n
        number_queue.append(new_n)

print(f"Part 2: {sum(int(x) for x in known)} , len: {len(known)}")  # 38080805
# %%
