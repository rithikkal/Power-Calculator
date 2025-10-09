print("Power Calculator")
base = int(input("Enter the base number: "))
n = int(input("Enter how many powers you want to calculate: "))
print(f"\nCalculating first {n} powers of {base}...\n")
# using ** symbol to put any number, such as 2, to the power of n, any number you choose, such as 3, it would be 8.
for exponent in range(1, n + 1):
    result = base ** exponent
    print(f"{base}^{exponent} = {result}")