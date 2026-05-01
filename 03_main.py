def find_largest_num(num1,num2,num3):
    if num1 >= num2 and num1 >= num3:
        return f"{num1} is the lragest of three"
    elif num2 >= num1 and num2 >= num3:
        return f"{num2} is the lragest of three"
    else:
        return f"{num3} is the lragest of three"

num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
num3 = int(input("Enter number 3: "))

result = find_largest_num(num1,num2,num3)
print(result)
    