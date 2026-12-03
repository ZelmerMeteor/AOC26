import sys

inputData = sys.stdin.read().strip().split("\n")

# print(inputData)

def checkSquare(grid,offX, offY, size,rot):
        if (grid[offY][offX+rot]=="#" and grid[offY+rot][offX+size]=="#" and grid[offY+size][offX-rot+size]=="#" and grid[offY-rot+size][offX]=="#"):
            return True
        else:
            return False
    

gridX = len(inputData[0])
gridY = len(inputData)

squareCount = 0

for size in range(1, min(gridX,gridY)):
    for i in range(gridX-size):
        for j in range(gridY-size):
            for rot in range(0,size):
                if checkSquare(inputData,i,j,size,rot): squareCount+=1


print(squareCount)
