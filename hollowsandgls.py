n=int(input("enter the val:"))
noc=n
for i in range(1,(n*2)):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,(noc+1)):
        if i==1 or  j==1 or j==noc  or i==((n*2)-1):
            print("* ",end="")
        else:
            print("  ",end="")
    print()
    if i<n:
        noc=noc-1
    else:
        noc=noc+1