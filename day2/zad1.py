import sys


def convertToInt(x):
    if (x=="r"): return 0
    elif(x=="o"): return 1
    elif(x=="y"): return 2
    elif(x=="g"): return 3
    elif(x=="b"): return 4
    elif(x=="v"): return 5
    else:return None
    

input_data = list(map(convertToInt, sys.stdin.read()))

# print(input_data)


distance = 0

curCheckpoint = 0
for x in input_data:
    temp = x-curCheckpoint
    curCheckpoint=x
    if temp<1:
        temp+=6
    distance+=temp

print(distance)