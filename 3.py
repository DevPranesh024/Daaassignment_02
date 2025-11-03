number = int(input("Enter an integer: "))
binary_str = bin(number)[2:]
print("Binary representation:", binary_str)

position = int(input("Enter position to check (0 for last bit): "))

if position < len(binary_str):
    bit_value = binary_str[-(position + 1)]
    print("Bit at position", position, "is", bit_value)
    print("True" if bit_value == '1' else "False")
else:
    print("Invalid position!")
