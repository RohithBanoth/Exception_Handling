# 1. ZeroDivisionError - Dividing a number by zero
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError as e:
    print("ZeroDivisionError:",e)

# 2. TypeError - Adding an integer and a string
try:
    a=10
    b="20"
    print(a+b)
except TypeError as e:
    print("TypeError:",e)

# 3. ValueError - Converting an invalid string into an integer
try:
    a="Rohith"
    print(int(a))
except ValueError as e:
    print("ValueError:",e)

# 4. IndexError - Accessing an index that does not exist
try:
    numbers=[10,20,30]
    print(numbers[5])
except IndexError as e:
    print("IndexError:",e)

# 5. KeyError - Accessing a dictionary key that does not exist
try:
    user={"name":"Rohith","age":25}
    print(user["city"])
except KeyError as e:
    print("KeyError:",e)

# 6. NameError - Accessing an undefined variable
try:
    print(employee_salary)
except NameError as e:
    print("NameError:",e)

# 7. AttributeError - Calling a string method on an integer
try:
    number=100
    print(number.upper())
except AttributeError as e:
    print("AttributeError:",e)

# 8. FileNotFoundError - Opening a file that does not exist
try:
    with open("missing_employee_file.txt","r") as file:
        print(file.read())
except FileNotFoundError as e:
    print("FileNotFoundError:",e)

# 9. ModuleNotFoundError - Importing a module that does not exist
try:
    import nonexistent_python_module_xyz
except ModuleNotFoundError as e:
    print("ModuleNotFoundError:",e)

# 10. TypeError - Passing missing arguments to a function
try:
    def add(a,b):
        return a+b
    print(add(10))
except TypeError as e:
    print("TypeError:",e)

# 11. ValueError - Removing an element that does not exist
try:
    numbers=[10,20,30]
    numbers.remove(50)
except ValueError as e:
    print("ValueError:",e)

# 12. TypeError - Iterating over an integer
try:
    number=100
    for i in number:
        print(i)
except TypeError as e:
    print("TypeError:",e)

# 13. TypeError - Modifying an immutable tuple
try:
    numbers=(10,20,30)
    numbers[0]=100
except TypeError as e:
    print("TypeError:",e)

# 14. ValueError - Unpacking more values than expected
try:
    a,b=[10,20,30]
except ValueError as e:
    print("ValueError:",e)

# 15. OverflowError - Converting a very large integer into a float
try:
    number=10**1000
    print(float(number))
except OverflowError as e:
    print("OverflowError:",e)

print("All examples completed successfully")