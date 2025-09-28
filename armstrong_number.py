def armstrongNumber(num):
    temp_num = num
    armstrong_num = 0
    while(temp_num > 0):
        last_digit = temp_num%10 #extracting the last digit
        armstrong_num += last_digit**len(str(num))
        temp_num//=10 #finding the remaining number except the last digit
    
    if armstrong_num == num:
        return "Armstrong Number"
    else:
        return "Not Armstrong Number"
    
    
n = int(input("Enter a Number: "))   
print(armstrongNumber(n))



