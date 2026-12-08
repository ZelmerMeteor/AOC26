import sys
from enum import Enum
import os

class D(Enum):
    ABS=0
    REL=1
    BET=2


# rawData = """

# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# """
# inputData = rawData.strip().splitlines()
    
rawData = open(os.path.dirname(os.path.abspath(__file__))+"/input.txt")
inputData = list(map(str.strip, rawData.readlines()))
rawData.close()

pointMap = {}


for line in inputData:
    line=line.split(" ")

    if line[2]=="at":
        coords = line[3].split(",")

        pointMap[line[0]] = {"type":D.ABS, "x":int(coords[0]), "y":int(coords[1])}

    elif line[2]=="between":

        pointMap[line[0]] = {"type":D.BET, "a":line[3], "b":line[5]}

    else:
        coords = line[2].split(",")

        pointMap[line[0]] = {"type":D.REL, "base": line[4],"x":int(coords[0]), "y":int(coords[1])}



tasks = []
tasks.append("SHOVEL")


while len(tasks)>0 and pointMap["SHOVEL"]["type"]!=D.ABS:
    point = tasks[len(tasks)-1]
    task = pointMap[point]

    if task["type"]==D.ABS:
        tasks.pop()
        continue

    if task["type"]==D.REL:
        base = pointMap[task["base"]]
        if base["type"]==D.ABS:
            x=task["x"]+base["x"]
            y=task["y"]+base["y"]

            pointMap[point]={"type":D.ABS, "x":x, "y":y}

        else:
            # if(task["base"] not in tasks):
                tasks.append(task["base"])

    if task["type"]==D.BET:
        a=task["a"]
        b=task["b"]

        taskA=pointMap[a]
        taskB=pointMap[b]

        if(taskA["type"]==D.ABS and taskB["type"]==D.ABS):
            x=(taskA["x"]+taskB["x"])//2
            y=(taskA["y"]+taskB["y"])//2

            pointMap[point]={"type":D.ABS, "x":x, "y":y}
        else:
            if(taskA["type"]!=D.ABS 
            #    and a not in tasks
                ): tasks.append(a)
            if(taskB["type"]!=D.ABS
                # and b not in tasks
                ): tasks.append(b)


print(pointMap["SHOVEL"])