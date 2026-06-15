open("6.txt","w").write("")
n = 4
COUNT = 0
for i in range(1,n+1):
    for j in range(1,i+1):
         COUNT += 1
         print(COUNT, end=" ")
         open("6.txt","a").write(str(COUNT) + " ")

    print()
    open("6.txt","a").write("\n")



