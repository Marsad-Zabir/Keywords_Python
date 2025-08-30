'''def a(a,b):
    return(a*b)
r=a(4,5)
print(r)'
for i in range(8):
    if i == 4:
        continue
    print(i)
for i in range(8):
    if i == 3:
        break
    print(i)
a=input("Please enter a word: ")
b=input("Please enter the word which you want to search: ")
for i in a:
    if i == b:
        print("The word is found")
        break
    else:
        print("Did not found")
a=int(input("Enter how much time you wanna loop it:"))
for i in range(a):
    if i % 20 == 0:
        print("Twist")
    elif i % 15 == 0:
        pass
    elif i % 5 == 0:
        print("Fizz")
    elif i % 3 == 0:
        print("Buzz")
    else:
        print(i)'''
var=int(input("Enter a number: "))
while var>0:
    var=var - 1
    if var == 5:
        continue
    print('\nCurrent variable value: ',var)
print('\nBye')
