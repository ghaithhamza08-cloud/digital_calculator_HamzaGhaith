

 











#                          MS










def sign_magnitude(number, bits):

    if bits < 2:
        raise ValueError("Bits must be at least 2")

    if abs(number) > (2 ** (bits - 1)) - 1:
        raise ValueError("Number is too large")

    sign = "0"

    if number < 0:
        sign = "1"

    magnitude = bin(abs(number))[2:]

    magnitude = magnitude.zfill(bits - 1)

    return sign + magnitude




#1's comblement
def ones_complement(number, bits):

    if bits < 2:
        raise ValueError("Bits must be at least 2")

    max_value = (2 ** (bits - 1)) - 1

    if abs(number) > max_value:
        raise ValueError("Number is too large")

    if number >= 0:
        return format(number, f"0{bits}b")

    positive_binary = format(abs(number), f"0{bits}b")

    inverted = ""

    for bit in positive_binary:

        if bit == "0":
            inverted += "1"

        else:
            inverted += "0"

    return inverted




















#2's complement



def twos_complement(number, bits):

    if bits < 2:
        raise ValueError("Bits must be at least 2")

    min_value = -(2 ** (bits - 1))
    max_value = (2 ** (bits - 1)) - 1

    if number < min_value or number > max_value:
        raise ValueError("Number is out of range")

    if number >= 0:
        return format(number, f"0{bits}b")

    positive_binary = format(abs(number), f"0{bits}b")

    inverted = ""

    for bit in positive_binary:

        if bit == "0":
            inverted += "1"

        else:
            inverted += "0"

    result = int(inverted, 2) + 1

    return format(result % (2 ** bits), f"0{bits}b")







#الاتحويلات
 




def decode_representation(binary, representation):

    if len(binary) < 2:
        raise ValueError("Bits must be at least 2")

    if any(bit not in "01" for bit in binary):
        raise ValueError("Invalid binary number")

    bits = len(binary)

    if representation == "unsigned":

        return int(binary, 2)

    elif representation == "ms":

        magnitude = int(binary[1:], 2)

        if binary[0] == "1":
            return -magnitude

        return magnitude

    elif representation == "ones":

        if binary[0] == "0":
            return int(binary, 2)

        inverted = ""

        for bit in binary:
            if bit == "0":
                inverted += "1"
            else:
                inverted += "0"

        return -int(inverted, 2)

    elif representation == "twos":

        value = int(binary, 2)

        if binary[0] == "1":
            value -= 2 ** bits

        return value

    else:
        raise ValueError("Unknown representation")


def encode_representation(number, representation, bits):

    if bits < 2:
        raise ValueError("Bits must be at least 2")

    if representation == "unsigned":

        if number < 0 or number > (2 ** bits) - 1:
            raise ValueError("Number is out of range")

        return format(number, f"0{bits}b")

    elif representation == "ms":

        return sign_magnitude(number, bits)

    elif representation == "ones":

        return ones_complement(number, bits)

    elif representation == "twos":

        return twos_complement(number, bits)

    else:
        raise ValueError("Unknown representation")


def convert_representation(binary, from_representation, to_representation):

    representations = ("unsigned", "ms", "ones", "twos")

    if from_representation not in representations:
        raise ValueError("Invalid source representation")

    if to_representation not in representations:
        raise ValueError("Invalid target representation")

    bits = len(binary)

    number = decode_representation(binary, from_representation)

    result = encode_representation(number, to_representation, bits)

    return result


