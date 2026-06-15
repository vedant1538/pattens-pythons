open("5.txt","w").write("")
n = 4
for i in range(1,n+1):
    for j in range(1,i+1):
         print(j, end=" ")
         open("5.txt","a").write(str(j) + " ")

    print()
    open("5.txt","a").write("\n")

