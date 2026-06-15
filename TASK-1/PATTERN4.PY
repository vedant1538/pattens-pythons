open("4.txt","w").write("")
n = 4
for i in range(1,n+1):
    for j in range(i):
         print(i, end=" ")
         open("4.txt","a").write(str(i) + " ")

    print()
    open("4.txt","a").write("\n")

