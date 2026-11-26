#binary_addition










def binary_addition(num1, num2):

    if not num1 or not num2:
        raise ValueError("Numbers cannot be empty")

    if any(bit not in "01" for bit in num1 + num2):
        raise ValueError("Invalid binary number")

    max_length = max(len(num1), len(num2))

    num1 = num1.zfill(max_length)
    num2 = num2.zfill(max_length)

    carry = 0
    result = ""

    for i in range(max_length - 1, -1, -1):

        total = int(num1[i]) + int(num2[i]) + carry

        result = str(total % 2) + result

        carry = total // 2

    if carry:
        result = "1" + result

    return result.lstrip("0") or "0"













































#binary_subtraction













def binary_subtraction(num1, num2):

    if not num1 or not num2:
        raise ValueError("Numbers cannot be empty")

    if any(bit not in "01" for bit in num1 + num2):
        raise ValueError("Invalid binary number")

    max_length = max(len(num1), len(num2))

    num1 = num1.zfill(max_length)
    num2 = num2.zfill(max_length)

    negative = False

    if (len(num1.lstrip("0")) < len(num2.lstrip("0")) or
        (len(num1.lstrip("0")) == len(num2.lstrip("0")) and num1 < num2)):

        num1, num2 = num2, num1
        negative = True

    borrow = 0
    result = ""

    for i in range(max_length - 1, -1, -1):

        difference = int(num1[i]) - int(num2[i]) - borrow

        if difference < 0:
            difference += 2
            borrow = 1

        else:
            borrow = 0

        result = str(difference) + result

    result = result.lstrip("0") or "0"

    if negative and result != "0":
        return "-" + result

    return result