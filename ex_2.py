#Prompt twice: first for the user's first name, second for their last name. Print the full name on line 1, and their initials (e.g., J.S.) on line 2.
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
 
print(first_name + " " + last_name)
print(first_name[0].upper() + "." + last_name[0].upper() + ".")
