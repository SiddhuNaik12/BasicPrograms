N=int(input("enter number:\n"))
if(N<1):
    print("enter the number greater than 1")
else:
    i=2
    while(i*i<=N):
        while(N%i==0):
            print(i)
            N //=i
        i+=1
    if(N>1):
        print(N)