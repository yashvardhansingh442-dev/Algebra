# Like terms = terms with the same variables and powers.
# Unlike terms = terms with different variables or powers.

# First term
coefficient1 = int(input("Enter first coefficient: "))
variable1 = input("Enter first variable: ")
power1 = int(input("Enter first power: "))

# Second term
coefficient2 = int(input("Enter second coefficient: "))
variable2 = input("Enter second variable: ")
power2 = int(input("Enter second power: "))

# Check like and unlike terms
if variable1 == variable2 and power1 == power2:

    # Add coefficients of like terms
    result = coefficient1 + coefficient2

    print("Like terms")
    print("Combined coefficient:", result)

else:
    print("Unlike terms")
    print("Cannot combine these terms")
