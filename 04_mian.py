def factorial(num):
    result = 1
    if num == 0:
        return 1
    else:
        for i in range(1,num+1):
            result = result * i
        
    return result

num = int (input("Enter number here: "))
fact = factorial(num)
print(fact)