cols = {"r" : 0, "o" : 1, "y" : 2,
        "g" : 3, "b" : 4, "v" : 5}

def score(instructions : list) -> int:
    position = 0
    dist = 0
    for char in instructions:
        future = cols[char]

        dist += (future - position + 5) % 6 + 1

        position = future

    return dist

with open("input.txt") as f:
    instructions = f.readline()

print(score(instructions))

sorted_list = sorted([char for char in instructions], key = lambda x : -1 * (cols[x] + 6) % 6)

print(score(sorted_list))