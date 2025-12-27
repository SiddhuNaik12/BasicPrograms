import random
n = int(input("Enter number of times to flip the coin: "))

if n <= 0:
    print("Error: Number of flips must be a positive integer")
else:
    heads = 0
    tails = 0
    
    for _ in range(n):
        if random.random() < 0.5:
            tails += 1
        else:
            heads += 1
    head_percentage = (heads / n) * 100
    tail_percentage = (tails / n) * 100
    # Output
    print(f"Heads: {head_percentage:.2f}%")
    print(f"Tails: {tail_percentage:.2f}%")
