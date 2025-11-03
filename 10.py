def karatsuba_multiply(a, b):
    
    if a < 10 or b < 10:
        return a * b

    digits = max(len(str(a)), len(str(b)))
    mid = digits // 2

    high_a, low_a = divmod(a, 10**mid)
    high_b, low_b = divmod(b, 10**mid)

    part1 = karatsuba_multiply(low_a, low_b)
    part2 = karatsuba_multiply((low_a + high_a), (low_b + high_b))
    part3 = karatsuba_multiply(high_a, high_b)

    return (part3 * 10**(2 * mid)) + ((part2 - part3 - part1) * 10**mid) + part1


if __name__ == "__main__":
    first_num = int(input("Enter first long integer: "))
    second_num = int(input("Enter second long integer: "))

    product = karatsuba_multiply(first_num, second_num)

    print(f"\nProduct using Karatsuba Multiplication:\n{product}")
