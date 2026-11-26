#1 AND

def AND(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return a & b



#2 OR


def OR(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return a | b




#3 NOT

def NOT(a):

    if a not in (0, 1):
        raise ValueError("Input must be 0 or 1")

    return not(a)



#4 NAND

def NAND(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return not (a & b)





#5  NOR



def NOR(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return not (a | b)





#6 XOR



def XOR(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return a ^ b






#  7 XNOR


def XNOR(a, b):

    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    return not (a ^ b)
