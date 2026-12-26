try :
    num1 = int(input("Enter  a number :"))
    num2 = int(input("Enter a number :"))
    x = num1/num2
except ZeroDivisionError :
 print("It is not valied due to 0")
except SyntaxError :
 print("It is not valied due to syntax")
except ValueError :
 print("It is not valied due to value")
else :
  print(x)
finally :
  print("Thanks for trying")
