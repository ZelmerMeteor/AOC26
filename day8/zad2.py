
seed="bdmwrvhq"
passStart=1514+100000000000000
passLen=16

# seed="abcde"
# passStart=60+100000000000000
# passLen=8


generated = list(seed)


i=1
acc=len(seed)

while acc<passStart:
    acc+=i
    i+=1

# acc to będzie pełna długość stringa który używa tego fragmentu jako swój ogon
# i to długość tego fragmentu i jego offset od początku
offset = i
internalOffset = passStart-(acc-offset)


minHeadLen = 2*offset
# print(minHeadLen)


i=1
while(len(generated)<minHeadLen):
    generated+=(generated[i-1:2*i-1])[::-1]
    i+=1


print(str.join("", generated[offset-1:2*offset-1][::-1][internalOffset:internalOffset+passLen]))

# print(str.join("",generated[passStart-1:passStart+passLen-1]))

