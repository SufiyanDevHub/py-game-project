def check_even_odd(num):

    if (num%2==0):
      return f"{num} is even number"
    else:
        return f"{num} is odd number"

num = int(input("Enter number here: "))
result = check_even_odd(num)
print(result)