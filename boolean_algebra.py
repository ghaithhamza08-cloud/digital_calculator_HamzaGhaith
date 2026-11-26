from gates import (AND, OR, NOT)

def boolean_and(a, b):
    return AND(a, b)


def boolean_or(a, b):
    return OR(a, b)


def boolean_not(a):
    return NOT(a)























def associative_or(a, b, c):
    return OR(OR(a, b), c) == OR(a, OR(b, c))


def associative_and(a, b, c):
    return AND(AND(a, b), c) == AND(a, AND(b, c))


def distributive_and(a, b, c):
    left = AND(a, OR(b, c))

    right = OR(AND(a, b), AND(a, c))

    return left == right


def distributive_or(a, b, c):
    left = OR(a, AND(b, c))

    right = AND(OR(a, b), OR(a, c))

    return left == right


def de_morgan_and(a, b):
    left = NOT(AND(a, b))

    right = OR(NOT(a), NOT(b))

    return left == right


def de_morgan_or(a, b):
    left = NOT(OR(a, b))

    right = AND(NOT(a), NOT(b))

    return left == right






















def absorption_or(a, b):

    left = OR(a, AND(a, b))

    right = a

    return left == right


def absorption_and(a, b):

    left = AND(a, OR(a, b))

    right = a

    return left == right


def consensus_law(a, b, c):

    left = OR(
        OR(AND(a, b), AND(NOT(a), c)),
        AND(b, c)
    )

    right = OR(AND(a, b), AND(NOT(a), c))

    return left == right





















def tokenize_expression(expression):

    tokens = []

    for char in expression:

        if char.isspace():
            continue

        tokens.append(char)
    if not tokens:
        raise ValueError("Expression cannot be empty")
    return tokens






































def validate_expression_tokens(tokens):

    allowed_tokens = "ABCDEFGHIJKLMNOPQRSTUVWXYZ01+.'()"

    for token in tokens:

        if token not in allowed_tokens:
            raise ValueError("Invalid character")

    return True



def evaluate_expression(expression, values):
    tokens = tokenize_expression(expression)

    validate_expression_tokens(tokens)

    position = 0

    def parse_or():

        nonlocal position

        result = parse_and()

        while position < len(tokens) and tokens[position] == "+":

            position += 1

            right = parse_and()

            result = OR(result, right)

        return result

    def parse_and():

        nonlocal position

        result = parse_factor()

        while position < len(tokens) and (
                tokens[position] == "." or
                tokens[position] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ01("
        ):

            if tokens[position] == ".":
                position += 1

            right = parse_factor()

            result = AND(result, right)

        return result
    def parse_factor():

        nonlocal position

        if position >= len(tokens):
            raise ValueError("Incomplete expression")

        token = tokens[position]

        if token in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            if token == "(":

                position += 1

                result = parse_or()

                if position >= len(tokens) or tokens[position] != ")":
                    raise ValueError("Missing closing parenthesis")

                position += 1

            elif token in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":

                if token not in values:
                    raise ValueError(f"Missing value for {token}")

                result = values[token]

                result = values[token]

                if type(result) is not int or result not in (0, 1):
                    raise ValueError("Values must be integer 0 or 1")

                position += 1

                position += 1

            elif token in "01":

                result = int(token)

                position += 1

            else:
                raise ValueError("Invalid expression")

            while position < len(tokens) and tokens[position] == "'":
                result = NOT(result)

                position += 1

            result = parse_or()

            if position != len(tokens):
                raise ValueError("Invalid expression")

            return result

