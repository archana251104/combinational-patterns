
n=int(input("enter the num: "))
noc=1

for i in range(1,(n*2)):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,(noc+1)):
        print("*",end="")
    print()
    if i<n:
        noc=noc+1
    else:
        noc=noc-1