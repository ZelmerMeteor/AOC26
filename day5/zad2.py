import sys
from collections import deque

inputData = list(sys.stdin.read().strip().split(" "))
# inputData = list("[1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]".split(" "))



operations = []

class Appender:

    def __init__(self, x):
        self.x=x

    def execute(self, state):
        if state>999:
            return state

        state*=10
        state+=self.x
        return state
    

class Multiplier:
    def __init__(self, x):
        self.x=x
    
    def execute(self, state):
        temp=state*self.x;
        if temp>9999:
            return state
        else:
            return temp
        
class Divider:
    def __init__(self, x):
        self.x=x
        
    def execute(self, state):
        state//=self.x;
        return state

class Octaler:        
    def execute(self, state):
        temp= oct(state)[2:]
        if len(temp)>4:
            return state
        else:
            return int(temp)

class Replacer:
    def __init__(self, x,y):
        self.x=x
        self.diff = y-x
    
    def execute(self, state):
        temp = state
        i=0
        while True:
            digit = temp%10
            if digit==self.x:
                state+=self.diff*(10**i)
            temp//=10
            i+=1
            if temp<=0: break
                
        
        return state

class Backspacer:
    def execute(self, state):
        state//=10
        return state



display=0
possibleVals = set()

for i in inputData:
    if i[1]=='b':
        operations.append(Backspacer())
    elif i[1]=='o':
        operations.append(Octaler())
    elif i[1]=='*':
        operations.append(Multiplier(int(i[2])))
    elif i[1]=='/':
        operations.append(Divider(int(i[2])))
    elif i[2]=='-':
        operations.append(Replacer(int(i[1]),int(i[4])))
    else:
        operations.append(Appender(int(i[1])))


possibleVals.add(0)

N=len(operations)


queue = deque()

queue.append(0)

while len(queue)>0:
    state = queue.popleft()
    for op in operations:
        res = op.execute(state)
        if res!=state:
            if res not in possibleVals:
                possibleVals.add(res)
                queue.append(res)
            


print (sum(possibleVals))