grid = [x.strip() for x in open("input.txt").readlines()]

trees = []

for row, i in enumerate(grid):
    for column, j in enumerate(i):
        if j == '#':
            trees.append((int(row),int(column)))

total = 0

# Part 1

for idx, location in enumerate(trees):
    for tree in trees[idx+1::]:
        if tree[0] == location[0]:
            offset = tree[1]-location[1]
            new_row = location[0]+offset
            if new_row <= len(grid)-1:
                if (new_row, location[1]) in trees and (new_row, tree[1]) in trees:
                    total += 1

print(f"Part 1: {total}")

# Part 2

part_2_dict = {}
for idx, location in enumerate(trees):
    part_2_dict[location] = {}
    for tree in trees[idx+1::]:
        offset = (tree[0]-location[0], tree[1]-location[1])
        part_2_dict[location][offset] = tree

part_2_total = 0
for i in part_2_dict:
    for j in part_2_dict[i]:
        reverse = (j[1],-j[0])
        second_point = part_2_dict[i][j]
        if part_2_dict[i].get(reverse) and part_2_dict[second_point].get(reverse):
            part_2_total += 1

print(f"Part 2: {part_2_total}")