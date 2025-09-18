python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age <= 12:
    category = "Child"
elif age <= 19:
    category = "Teen"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior"

print(f"\nName: {name}")
print(f"Age: {age}")
print(f"Category: {category}")


