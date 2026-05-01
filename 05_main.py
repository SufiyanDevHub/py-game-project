def Prime_num(num):
    if num <=1:
        return f"{num} is not prime number"

    for i in range(2,num):
        if num% i==0:
            return f"{num} is not prime number"
            
    return f"{num} is prime number"
num = int(input("Enter number here: "))
result = Prime_num(num)
print(result)