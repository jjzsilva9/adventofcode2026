import scipy

with open("input.txt") as f:
    grid = []
    for line in f.readlines():
          grid.append(list(line.rstrip("\n")))

### PART 1 ###

ans = 0
for squareSize in range(1, len(grid)):
     lt = (0, 0)
     rt = (squareSize, 0)
     lb = (0, squareSize)
     rb = (squareSize, squareSize)

     for height in range(len(grid) - squareSize):
          for width in range(len(grid[0]) - squareSize):
               if grid[width][height] == grid[width + squareSize][height] == grid[width][height + squareSize] == grid[width + squareSize][height + squareSize] == "#":
                    ans += 1

print(ans)

### PART 2 ###
ans = 0
for squareSize in range(1, len(grid)):
     lt = (0, 0)
     rt = (squareSize, 0)
     lb = (0, squareSize)
     rb = (squareSize, squareSize)

     for height in range(len(grid) - squareSize):
          for width in range(len(grid[0]) - squareSize):
               for rotation in range(squareSize):
                    if grid[width + rotation][height] == grid[width + squareSize][height + rotation] == grid[width][height + squareSize - rotation] == grid[width + squareSize - rotation][height + squareSize] == "#":
                         ans += 1

print(ans)