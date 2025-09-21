file=open("codingal.txt","r")
for i in range(4):
    line=file.readline()
    if not line:
        break
    print(line)
file.close()    