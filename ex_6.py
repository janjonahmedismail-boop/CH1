#Prompt twice for an integer and print their product. Next, test entering a decimal (e.g., 2.5) and then text (e.g., 'abc'). Observe what happens and why!
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
 
product = num1 * num2
 
print("Product:", product)
#Why? int() only accepts valid whole-number strings, not decimal strings like 2.5 or text like 'abc'(raises ValueError)
