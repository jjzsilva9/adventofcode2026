import heapq

ids = {}

with open("input.txt") as f:
    while id := f.readline():
        id = int(id)
        if id in ids.keys():
            ids[id] += 1
        else:
            ids[id] = 1

    ids_tup = [(v, k) for k, v in ids.items()]
    largest = heapq.nlargest(3, ids_tup)
    smallest = heapq.nsmallest(3, ids_tup)

    print(largest[0][1] * largest[1][1] * largest[2][1])
    print(smallest[0][1] * smallest[1][1] * smallest[2][1])