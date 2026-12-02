data = open("input.txt").read()

def color_run(instructions):
    measuring_stick = "roygbvroygbv"
    current_position = "r"
    total = 0
    for i in instructions:
        newstick = measuring_stick[measuring_stick.index(current_position)+1::]
        total += newstick.index(i)+1
        current_position = i
    return total

def rearrange(instructions):
    preference = "oygbvr"
    color_counts = {k:instructions.count(k) for k in set(data)}
    color_order = sorted(color_counts.items(), key=lambda color: preference.index(color[0]), reverse=True)
    return "".join(c[0]*c[1] for c in color_order)

print(f"Part 1: {color_run(data)}")
print(f"Part 2: {color_run(rearrange(data))}")