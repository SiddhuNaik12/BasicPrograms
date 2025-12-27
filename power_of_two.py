N=int(input("enter number:"))
if N<0 or N>31:
    print("Error:Only works if 0 <= N < 31 since 2^31 overflows an int")
else:
    print("Table of the power of 2")
    for i in range(N+1):
        print("2 ^",i,":",2**i)
        
        