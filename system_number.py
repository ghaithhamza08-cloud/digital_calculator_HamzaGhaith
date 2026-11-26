def decimal_to_binary(number):

    if number < 0:
        raise ValueError("Number must be positive")

    if number == 0:
        return "0"

    binary = ""

    while number > 0:

        remainder = number % 2

        binary = str(remainder) + binary

        number = number // 2

    return binary




#decimal_to_octal






def decimal_to_octal(number):

    if number < 0:
        raise ValueError("Number must be positive")

    if number == 0:
        return "0"

    octal = ""

    while number > 0:

        remainder = number % 8

        octal = str(remainder) + octal

        number = number // 8

    return octal








#decimal_to_hexadecimal





def decimal_to_hexadecimal(number):

    if number < 0:
        raise ValueError("Number must be positive")

    if number == 0:
        return "0"

    digits = "0123456789ABCDEF"

    hexadecimal = ""

    while number > 0:

        remainder = number % 16

        hexadecimal = digits[remainder] + hexadecimal

        number = number // 16

    return hexadecimal




#binary_to_decimal



def binary_to_decimal(binary):

    decimal = 0

    power = 0

    for digit in reversed(binary):

        decimal += int(digit) * (2 ** power)

        power += 1

    return decimal








#octal to dicemal













def octal_to_decimal(octal):

    decimal = 0

    power = 0

    for digit in reversed(octal):

        decimal += int(digit) * (8 ** power)

        power += 1

    return decimal









#hexadecimal to decimal









def hexadecimal_to_decimal(hexadecimal):

    decimal = 0

    power = 0

    digits = "0123456789ABCDEF"

    hexadecimal = hexadecimal.upper()

    for digit in reversed(hexadecimal):

        value = digits.index(digit)

        decimal += value * (16 ** power)

        power += 1

    return decimal






#المستخدم دخل كل حاجه بشكل صحيح

def validate_number(number, base):

    digits = {
        2: "01",
        8: "01234567",
        10: "0123456789",
        16: "0123456789ABCDEF"
    }

    if base not in digits:
        raise ValueError("Unsupported number system")

    number = number.upper()

    if number == "":
        raise ValueError("Number cannot be empty")

    for digit in number:

        if digit not in digits[base]:

            raise ValueError(
                f"Invalid digit {digit} for base {base}"
            )

    return True











#شامل كل شيء فوق

def convert_number(number, from_base, to_base):
    validate_number(number, from_base)

    # Check target base


    if to_base not in (2, 8, 10, 16):
        raise ValueError("Unsupported target base")



    # Convert input to Decimal

    if from_base == 2:
        decimal = binary_to_decimal(number)

    elif from_base == 8:
        decimal = octal_to_decimal(number)

    elif from_base == 10:
        decimal = int(number)

    elif from_base == 16:
        decimal = hexadecimal_to_decimal(number)

    else:
        raise ValueError("Invalid source base")

    # Convert Decimal to target base

    if to_base == 2:
        return decimal_to_binary(decimal)

    elif to_base == 8:
        return decimal_to_octal(decimal)

    elif to_base == 10:
        return str(decimal)

    elif to_base == 16:
        return decimal_to_hexadecimal(decimal)

    else:
        raise ValueError("Invalid target base")



















