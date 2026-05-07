def compare_numbers(num1, num2):
     if num1 > num2:
         print(num1, "is greater than num2")
     elif num2 > num1:
      print(num2, "is greater then num1")
     else:
        print("Both numbers are equal")

number1 = float(input("Enter first number:"))
number2 = float(input("Enter the second number:"))

print("compare", compare_numbers(number1, number2))