## Prime Number Project
## Created by Kyle Caron

# Used to get number from user for range

prime = int(input("Please enter a number above 2:"))

# For loop starts at 2, upping the prime until it reaches the range. Assume all numbers are prime

for each in range(2, prime + 1):
    is_prime = True

# Second loop that checks to see if number is divisible by each iteration after 2. If it can't, flag as false and don't print


    for loop in range(2, each):
        if each % loop == 0:
            is_prime = False
            break

    if (prime % prime == 0):
        print (prime)