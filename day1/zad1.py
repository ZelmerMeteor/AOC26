import sys

input_data = list(map(int,sys.stdin.read().split()))
numbersMap = [0]*1000

for num in input_data:
    numbersMap[num]+=1

maxNums = [0]*3


for i in range(3):
    maxCurCount = 0
    maxCurIndex = 0
    for j in range(len(numbersMap)):
        if(numbersMap[j]>maxCurCount):
            maxCurCount=numbersMap[j]
            maxCurIndex=j

    maxNums[i]=maxCurIndex
    numbersMap[maxCurIndex]=0


product = 1

for num in maxNums:
    product*=num

print(maxNums)
print(product)
