open("3.txt","w").write("")
for i in range(1, 5):
    #print("*"*i)
    txt = "*"*i
    print(txt)
    open("3.txt","a").write(txt+"\n")


