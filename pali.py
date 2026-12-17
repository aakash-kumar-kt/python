# num = int(input("enter any number: "))
# rev = 0 
# while num > 0 :
#     digit = num % 10 
#     rev = rev * 10 + digit 
#     num = num // 10

# print(rev)
num = 1234
while num > 10 :

    num= num // 10

print(num)


num = 1234
smallest = 9 
while num > 0 :
    digit = num % 10

    if digit < smallest:
        largest = digit

    num= num // 10

print(smallest)