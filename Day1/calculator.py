print("----SIMPLE CALCULATOR----")
num1=float(input("Enter first Number:"))
operator =float( input("Enter Operator (+,-,*,/):"))
num2=float(input("Enter Second Number:"))

if operator == "+":
    print("Result: " ,num1 + num2)

elif operator =="-":
    print("Result:",num1-num2)
    

elif operator == "*":
    print("Result:" ,num1*num2)
    

elif operator == "/":
    if num2 != 0:
     print ("Result:",num1/num2)
    else:
     print("ERROR: cannot divide by 0")
     


else:
    print("Invalid Operator")     
        