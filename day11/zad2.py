rawData ="""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

# rawData=open("input.txt").read()

acc=2026

def parseLine(line):
    x=0
    dir=True
    gt=None
    comp=0
    line = line.split()
    if len(line)>5 and line[5]=="if":
        if line[7]==">":
            gt=True
                
        else:
            gt=False

        comp=int(line[8])


    if line[3]=="+":
        x=int(line[4])
    else:
        dir=False
        x=int(line[2])

    instructions.append(Instruction(x,dir,gt,comp))



class Instruction:

    def __init__(self, x, dir=True, gt=None ,comp=0):
        self.x=x
        self.dir=dir
        self.gt=gt
        self.comp=comp
        self.targets=set()
        self.candidates=set()

    def compare(self, acc):
        return acc>self.x if self.gt else acc<self.x 

    def findCandidates(self):
        # print(list(self.targets))
        for i in self.targets:
            if self.gt!=None:
                if self.dir: preOp = i-self.x
                else: preOp=self.x-i

                if self.compare(preOp): self.candidates.add(preOp)
                if not self.compare(i): self.candidates.add(preOp)

            else:
                if self.dir: self.candidates.add(i-self.x)
                else: self.candidates.add(self.x-i)
    


instructions=[]

for line in rawData.splitlines():
    parseLine(line)

instructions.reverse()

instructions[0].targets.add(2026)
instructions[0].findCandidates()

for i in range(1,len(instructions)):
    inst = instructions[i]
    inst.targets = instructions[i-1].candidates
    inst.findCandidates()

print(instructions[-1].candidates)
