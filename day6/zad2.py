import sys
import os
import math
from collections import deque

rawData = open(os.path.dirname(os.path.abspath(__file__))+"\\input.txt")

# inputData = list(sys.stdin.read().strip().split("\n"))
inputData = list(rawData.read().strip().split("\n"))
rawData.close()
# inputData = list("""7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3""".strip().split("\n"))


n=-1
temp = []

def firstPass(line,n):    
    u,vs=line.split("-")
    u=int(u)
    vs=list(map(int,vs.split(",")))

    temp.append((u,vs))

    n=max(n,u)
    n=max(n,max(vs))
    return n


def secondPass(pair):
    u=pair[0]
    neighbours = pair[1]

    for v in neighbours:
        if v not in G[u]: G[u].append(v)
        if u not in G[v]: G[v].append(u)


for line in inputData:
    n=firstPass(line,n)

del inputData

G=[[]for _ in range(n+1)]

for pair in temp:
    secondPass(pair)

del temp


actualN = 0
for i in G:
    if len(i)>0:
        actualN+=1
sqSize = int(math.sqrt(actualN))


unfolded = [
    [-1]*sqSize for _ in range(sqSize)
]

corners=set()
for u in range(n+1):
    vs=G[u]
    if len(vs)==2:
        corners.add(u)
    if len(corners)==4:
        break


visited=[False]*(n+1)
parents=[-1]*(n+1)
dist=[-1]*(n+1)
queue=deque()

def bfs(u):
    for v in G[u]:
        if not visited[v] and len(G[v])<4:
            queue.append(v)
            visited[v]=True
            dist[v]=dist[u]+1
            parents[v]=u

cornerCount=0

startCorner =corners.pop() 
dist[startCorner]=0
visited[startCorner]=True
queue.append(startCorner)
while len(queue)>0:
    u=queue.popleft()
    bfs(u)

print(corners)


markers = {}

# top left

unfolded[0][0]=startCorner

# top right
for corner in corners:
    # print(dist[corner])
    if dist[corner]==sqSize-1:
        corners.remove(corner)
        unfolded[0][sqSize-1]=corner
        for i in range(sqSize-1):
            corner=parents[corner]
            unfolded[0][sqSize-2-i]=corner
        break
# print(unfolded)
            
# bottom left
for corner in corners:
    if dist[corner]==sqSize-1:
        corners.remove(corner)
        unfolded[sqSize-1][0]=corner
        for i in range(sqSize-1):
            corner=parents[corner]
            unfolded[sqSize-2-i][0]=corner
        break


center=sqSize//2

for row in range(1,sqSize):
    for col in range(1,sqSize):
        for v in G[unfolded[row-1][col]]:
            if v in G[unfolded[row][col-1]] and v!=unfolded[row-1][col-1]:
                unfolded[row][col]=v
                if v in (1,2,3,2026):
                    markers[v]=(row,col)
                break
   

targets = {
    1:(47,30),
    2:(29,59),
    3:(56,35)
}

def flipCoords(x,y,coords):
    for i in coords.keys():
        if x: coords[i]=(actualN-1-coords[i][0],coords[i][1])
        if y: coords[i]=(coords[i][0], actualN-1-coords[i][1])
    return coords


def rotateCockwise(coords):
    for i in coords.keys():
        coord = coords[i]
        coords[i] = (coord[1], sqSize-1-coord[0])
    return coords
    
def checkOffset(coords):
    offX=targets[1][0]-coords[1][0]
    offY=targets[1][1]-coords[1][1]

    if (targets[2][0]-coords[2][0]!=offX 
        or targets[2][1]-coords[2][1]!=offY
        or targets[3][0]-coords[3][0]!=offX 
        or targets[3][1]-coords[3][1]!=offY
        ):
            return False
    else:
        print(offX+markers[2026][0],offY+markers[2026][1])
        return True



for i in range(3):
    checkOffset(markers)
    markers = flipCoords(True,False,markers)
    checkOffset(markers)
    markers = flipCoords(False,True,markers)
    checkOffset(markers)
    markers = flipCoords(True,False,markers)
    checkOffset(markers)
    markers = flipCoords(False,True,markers)
    markers = rotateCockwise(markers)



# abysmal dogshi