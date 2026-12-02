import sys

input_data = sys.stdin.read()
# input_data = "vrvbvg"

pointCounts = {
    'r':0,
    'o':0,
    'y':0,
    'g':0,
    'b':0,
    'v':0,
      }


for x in input_data:
    pointCounts[x]+=1

distance = 0



mapping = ['r','v','b','g','y','o']

lastTarget=0
for i in range(6):
    target = mapping[i]

    count = pointCounts[target]

    if count>0:
        distance+=(6-i+lastTarget)
        lastTarget=i
        if count>1:
            distance+=(count-1)*6

print(distance)
