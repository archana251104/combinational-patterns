n=int(input("enter the n value: "))

for i in range(n,(1-1),-1):           #outer loop
    for j in range(1,(i+1)):        #inner loop
        print("*",end="")
    print()