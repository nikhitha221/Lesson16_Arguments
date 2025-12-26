def cube(number):
    return number * number * number

def divisible(num):
    if num % 3 == 0:
        return cube(num)
    else:
        return num
    
no = int(input("Enter the number: "))
print("The value is" , divisible(no))