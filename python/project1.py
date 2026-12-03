

# Collects user information
first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
favourite_number = float(input("Enter your favourite number: "))

# Boolean data type , this was just metesting how boolean works 
is_student = True

# Combines names
full_name = f"{first_name} {surname}"

# Greeting
print(f"\nWelcome, {full_name}!")

# Display name in different formats
print("UPPERCASE:", full_name.upper())
print("Title Case:", full_name.title())

# Calculates age in months
age_in_months = age * 12
print(f"Age in months: {age_in_months}")

# Rounds favourite number
rounded_number = round(favourite_number, 2)
print(f"Favourite number (rounded): {rounded_number}")

# Displays data types
print("\nData Types:")
print("First Name:", type(first_name))
print("Surname:", type(surname))
print("Age:", type(age))
print("Favourite Number:", type(favourite_number))
print("Is Student:", type(is_student))