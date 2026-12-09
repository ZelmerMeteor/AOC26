
# inputData="""..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# .........."""

import os


rawData = open(os.path.dirname(os.path.abspath(__file__)) +"/input.txt")
inputData = list(map(str.strip, rawData.readlines()))
# print(inputData)
board = list(map(lambda x: list(x), inputData))

# board = list(map(lambda x: list(x), inputData.splitlines()))

width=len(board[0])
height=len(board)


traceTime={
    "|":2,
    "-":3,
    "F":5,
    "7":7,
    "L":11,
    "J":13
}


def checkSurroundings(row,col):
    possibleConns=[False]*4
    mandatory=[False]*4

    # borders
    # if row==0: possibleConns[0]=False
    # if col==width-1: possibleConns[1]=False 
    # if row==height-1: possibleConns[2]=False
    # if col==0: possibleConns[3]=False

    if row>0 and board[row-1][col] in "F7|.":
        possibleConns[0]=True
        if board[row-1][col] in "F7|":
            mandatory[0]=True


    if col<width-1 and board[row][col+1] in "7J-.": 
        possibleConns[1]=True
        if board[row][col+1] in "7J-":
            mandatory[1]=True


    if row<height-1 and board[row+1][col] in "LJ|.": 
        possibleConns[2]=True
        if board[row+1][col] in "LJ|":
            mandatory[2]=True


    if col>0 and board[row][col-1] in "LF-.": 
        possibleConns[3]=True
        if board[row][col-1] in "LF-":
            mandatory[3]=True

    # print(row,col,possibleConns)

    possibleCount=0
    for i in possibleConns:
        if i: possibleCount+=1

    selected=[False]*4

    mandatoryCount=0
    for i in mandatory:
        if i: mandatoryCount+=1

    if mandatoryCount==2:
        selected=mandatory

    if possibleCount==2:
        selected=possibleConns


    if mandatoryCount==2 or possibleCount==2:
        if selected[0]and selected[1]:return"L"
        if selected[0]and selected[2]:return"|"
        if selected[0]and selected[3]:return"J"
        if selected[1]and selected[2]:return"F"
        if selected[1]and selected[3]:return"-"
        if selected[2]and selected[3]:return"7"

    
    else: return "."

totalTime=0

while True:
    changes=False
    for i in range(height):
        for j in range(width):
            if board[i][j]==".":
                board[i][j]=checkSurroundings(i,j)
                if board[i][j]!=".":
                    changes+=True
                    # print(board[i][j], i, j, traceTime[board[i][j]]*(1+i+j*1000))
    # print(changes)

    if not changes:
        break


for i in range(height):
    for j in range(width):
        if board[i][j] not in ".#":
            totalTime+=traceTime[board[i][j]]*(1+i+j*1000)
        

print(totalTime)

# lines =[]
# for i in board:
#     lines.append(str.join("", i))

# stringified = str.join("\n", lines)

# print(stringified)