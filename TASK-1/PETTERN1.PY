open("1.txt","w").write("")
for i in range(4, 0,-1):
    # print("*"*i)
    txt = "*"*i
    print(txt)
    open("1.txt","a").write(txt+"\n")