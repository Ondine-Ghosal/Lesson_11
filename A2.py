def divide(dividend, divisor):
    sign = (-1 if((dividend < 0) ^ (divisor < 0)) else 1)
    dividend = abs(dividend)
    divisor = abs(divisor)
    quotientNum = 0
    tempNum = 0

    for i in range(31, -1, -1):
        if (tempNum + (divisor << i) <= dividend):
            tempNum += divisor << i
            quotientNum |= 1 << i

    if sign == -1:
        quotientNum = -quotientNum
    return quotientNum

a = int(input("Enter a for a/b: "))
b = int(input("Enter b for a/b: "))
print("Result of ", a, "/", b, "is", divide(a, b))


