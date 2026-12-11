# rawData ="""acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359"""

rawData=open("input.txt").read()

acc=2026


def parseLine(line,acc):
    flag=True
    line = line.split()
    if len(line)>5 and line[5]=="if":
        if line[7]==">":
            if acc<=int(line[8]):
                flag=False
        else:
            if acc>=int(line[8]):
                flag=False

    if flag:
        if line[3]=="+":
            acc+=int(line[4])
        else:
            acc = int(line[2])-acc

    return acc

for line in rawData.splitlines():
    acc=parseLine(line,acc)

print(acc)