import sys
from collections import deque

def convertToInt(x):
    if (x=="?"):
        return -1

    if (x=="r"): return 0
    elif(x=="o"): return 1
    elif(x=="y"): return 2
    elif(x=="g"): return 3
    elif(x=="b"): return 4
    elif(x=="v"): return 5



code = list(map(convertToInt,filter(lambda x: x!="\n", sys.stdin.read())))

significantIndicies = []

for i in range(len(code)):
    char=code[i]
    if char>=0:
        significantIndicies.append(i)         


def testCandidate(candidate):
    testInstructions=(candidate*(len(code)//len(candidate) +1))[:len(code)]
    
    for i in significantIndicies:
        if testInstructions[i]!=code[i]:
            return i
    return -1

instructions=[]


if code[0]>0:
    instructions=[0]
else:
    instructions=[code[0]]


while len(instructions)<=len(code):
    res = testCandidate(instructions)
    if res<0:
        break

    # try to replace one in existing set
    potentialInstructions = instructions.copy()
    potentialInstructions[res%len(potentialInstructions)]=code[res]

    effect = testCandidate(potentialInstructions)
    if effect<0:
        instructions=potentialInstructions
        break

    if effect<res:
        # we made it worse!
        instructions.append(0)
    else:
        instructions=potentialInstructions

print(len(instructions))