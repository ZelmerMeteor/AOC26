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

for row in range(1,center+1):
    for col in range(1,sqSize):
        for v in G[unfolded[row-1][col]]:
            if v in G[unfolded[row][col-1]] and v!=unfolded[row-1][col-1]:
                unfolded[row][col]=v
                break

        if row==center and col==center:
            break

print(unfolded)
# print(G)


print(unfolded[center][center])