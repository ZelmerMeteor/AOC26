seed="bdmwrvhq"
passStart=1514
passLen=16

# seed="abcde"
# passStart=60
# passLen=8


generated = list(seed)

i=1
while(len(generated)<passStart+passLen):
    generated+=(generated[i-1:2*i-1])[::-1]
    i+=1

print(str.join("",generated[passStart-1:passStart+passLen-1]))

