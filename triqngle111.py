n=int(input("enter the val:"))
for i in range(1,(n+1)):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,(i+1)):
        if i==j or i==n or j==1:
            print("* ",end="")
        else:
            print("  ",end="")
    print()