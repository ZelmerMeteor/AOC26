import sys

input_data = list(map(int,sys.stdin.read().split()))
numbersMap = [0]*1000

for num in input_data:
    numbersMap[num]+=1

minNums = [1000]*3


for i in range(3):
    minCurCount = 1000
    minCurIndex = 0
    for j in range(len(numbersMap)):
        if(numbersMap[j]>0 and numbersMap[j]<minCurCount ):
            minCurCount=numbersMap[j]
            minCurIndex=j

    minNums[i]=minCurIndex
    numbersMap[minCurIndex]=1000


product = 1

for num in minNums:
    product*=num

print(minNums)
print(product)
