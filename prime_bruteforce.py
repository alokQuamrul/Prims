def isPrime(num):
    if num <= 1: #excluding all the negative numbers, 0 and 1
        return "Not Prime"
    for i in range(2,num):
        if num%i==0: #from 2 to n-1, all the numbers are being checked as factors 
            return "Not Prime"
    return "Prime" #if no factor is found then resulting the number as Prime

n = int(input("Enter a number: "))
print(isPrime(n))
    