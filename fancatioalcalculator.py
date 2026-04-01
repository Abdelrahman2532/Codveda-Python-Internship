
def add(n1, n2):
        print(num1 + num2)

def sub(n1,n2):
        print(num1 - num2)

def mul(n1,n2):
        print(num1 * num2)

def div(n1,n2):
    if num2 == 0 :
        print("math error")
    else:
        print(num1 / num2)

num1 = float(input("Enter num.1:"))
operate = input("Enter operate(+, -, *, /):")
num2 = float(input("Enter num.2:"))

if operate == "+":
    add(num1, num2)

elif operate == "-":
    sub(num1, num2)

elif operate == "*":
    mul(num1, num2)

elif operate == "/":
    div(num1, num2)

else:
    print("Invalid operator")



