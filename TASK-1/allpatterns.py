open("allpatterns.txt","w").write("")
for i in range(1, 5):
    #print("*"*i)
    txt1 = "*"*i
    print(txt1)
    open("allpatterns.txt","a").write(txt1+"\n")

print("-----------------------")

open("allpatterns.txt","a").write("\n ---------------------------\n")
for i in range(4, 0,-1):
    # print("*"*i)
    txt2 = "*"*i
    print(txt2)
    open("allpatterns.txt","a").write(txt2+"\n")

print("-----------------------")

open("allpatterns.txt","a").write("\n ---------------------------\n")

for i in range(4):
    #print("####")
    txt3 = "####"
    print(txt3)
    open("allpatterns.txt","a").write(txt3+"\n")



