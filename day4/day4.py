data = [x.strip() for x in open("testinput.txt").readlines()]

total = 0
for i in data:
    all_chars = set(i)
    for idx,j in enumerate(i):
        if j != "?" and j not in all_chars: