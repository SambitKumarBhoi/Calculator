# Display the calculator menu to the user
print("select an option")
print("1. for +")
print("2. for -")
print("3. for ×")
print("4. for ÷")
print("\n")

# Get the user's menu choice as an integer
option = int(input("enter your option\n"))

if option == 1:
    print("\nsum\n")
    a = int(input("enter 1st number\n"))
    b = int(input("enter 2nd number\n"))
    result = a + b
    print("\nresult")
    print(f"{a}+{b}={result}")

elif option == 2:
    print("\nsubtract\n")
    a = int(input("enter 1st number\n"))
    b = int(input("enter 2nd number\n"))
    result = a - b
    print("\nresult")
    print(f"{a}-{b}={result}")

elif option == 3:
    print("\nmultiply\n")
    a = int(input("enter 1st number\n"))
    b = int(input("enter 2nd number\n"))
    result = a * b
    print("\nresult")
    print(f"{a}×{b}={result}")

elif option == 4:
    print("\ndivision\n")
    a = int(input("enter 1st number\n"))
    b = int(input("enter 2nd number\n"))
    result = a / b
    print("\nresult")
    print(f"{a}÷{b}={result}")
