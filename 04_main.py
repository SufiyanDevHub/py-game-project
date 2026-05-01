#user se input lena he or n number tak sum krna he 

def sum_num(num):
    total = 0
    for i in range(1,num+1):

        total = total + i
        
        
    return total
        
num = int(input("Enter number here:"))
result = sum_num(num)
print(result)
