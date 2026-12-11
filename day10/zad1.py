from collections import deque
import os


rawData = open(os.path.dirname(os.path.abspath(__file__))+"/input.txt").read()

mazeStrings = rawData.split("\n\n")


# inputData="""###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################"""


def solveMaze(inputData):

    localSum=0

    print("###############################")

    mazeMap = list(map(lambda x: list(x) ,inputData.splitlines()))
    # print(mazeMap)

    rows = len(mazeMap)
    cols=len(mazeMap[0])

    robots=[]
    shelters=[]

    for i in range(rows):
        for j in range(cols):
            if mazeMap[i][j]=="@":robots.append((i,j))
            if mazeMap[i][j]=="S":shelters.append((i,j))

    dist=[[None]*cols for _ in range(rows)]
    visited=[[False]*cols for _ in range(rows)]

    directions = [
        (-1,0),(0,1),(1,0),(0,-1)
    ]

    def bfs(start, queue):
        for dir in directions:
            coords=(start[0]+dir[0],start[1]+dir[1])
            if mazeMap[coords[0]][coords[1]]in".S" and not visited[coords[0]][coords[1]]: 
                visited[coords[0]][coords[1]]=True
                dist[coords[0]][coords[1]]=dist[start[0]][start[1]]+1
                queue.append(coords)


    
    for robot in robots:
        queue=deque()
        queue.append(robot)
    
        dist[robot[0]][robot[1]]=0
        visited[robot[0]][robot[1]]=True
        


        while len(queue)>0:
            u=queue.popleft()

            bfs(u,queue)


    for shelter in shelters:
        # print(dist[shelter[0]][shelter[1]])
        localSum+=dist[shelter[0]][shelter[1]]

    return localSum


    # print(dist)
# solveMaze(inputData)

answer=1

for maze in mazeStrings:
    answer*=solveMaze(maze)

print (answer)