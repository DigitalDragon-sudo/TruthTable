def calculate_output(A, B, C):
    AND1 = A & B
    Q = AND1 | C
    return Q

A = int(input("Enter value for A (0 or 1): "))
B = int(input("Enter value for B (0 or 1): "))
C = int(input("Enter value for C (0 or 1): "))

output = calculate_output(A, B, C)
print(f"The output Q is: {output}")
