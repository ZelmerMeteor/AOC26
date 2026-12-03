import sys

inputData = sys.stdin.read().strip().split("\n")
print(inputData)

def checkSquare(grid,offX, offY, size):
    if grid[offY][offX]=="#" and grid[offY+size][offX]=="#" and grid[offY][offX+size]=="#" and grid[offY+size][offX+size]=="#":
        return True
    else:
        return False
    

gridX = len(inputData[0])
gridY = len(inputData)

squareCount = 0

for size in range(1, min(gridX,gridY)):
    for i in range(gridX-size):
        for j in range(gridY-size):
            if checkSquare(inputData,i,j,size): squareCount+=1


print(squareCount)
