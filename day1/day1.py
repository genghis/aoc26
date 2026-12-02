data = [x.strip() for x in open('input.txt')]
data_counts = {int(k):data.count(k) for k in set(data)}

def get_part_numbers(reversed):
    ids = sorted(data_counts.items(), key=lambda id: id[1], reverse=reversed)[0:3]
    return ids[0][0]*ids[1][0]*ids[2][0]

print(f"part 1: {get_part_numbers(True)}")
print(f"part 2: {get_part_numbers(False)}")