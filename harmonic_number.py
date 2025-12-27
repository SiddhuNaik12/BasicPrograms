N=int(input("enter number:\n"))
if(N!=0):
 harmonic=0.0
 for i in range(1,N+1):
    harmonic +=1/i
 print(f"Harmonic value is {harmonic:.5f}")
else:
 print("Error: N must not be zero")