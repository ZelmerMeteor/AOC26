import sys
from collections import deque

inputData = sys.stdin.read().strip().split("\n")

totalInstructionCount = 0

for code in inputData:
    minInstructions=1

    significantIndicies = []
    
    chars = ''
    for i in range(len(code)):
        char=code[i]
        if char!="?":
            significantIndicies.append(i) 
            if char not in chars:
                chars+=char

    
    
    def testCandidate(candidate):
        testInstructions=(candidate*(len(code)//len(candidate) +1))[:len(code)]
        
        for i in significantIndicies:
            if testInstructions[i]!=code[i]:
                return False
        return True

    if len(chars)<=1:
        totalInstructionCount+=minInstructions
        continue

    instructions=""

    if code[0]!="?": instructions=code[0]

    queue = deque() 
    queue.append(instructions) 
    

    def bsGenerator():
        left = queue.popleft()
        if len(left)<len(code):

            for char in chars:
                candidate = left+char
                if testCandidate(candidate):
                    return len(candidate)
                queue.append(candidate)
        return -1

    while len(queue)>0:
        res=bsGenerator()
        if res>0:
            minInstructions=res
            break
    
    totalInstructionCount+=minInstructions

print(totalInstructionCount)