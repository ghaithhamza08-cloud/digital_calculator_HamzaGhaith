from boolean_algebra import evaluate_expression








def extract_variables(expression):
    variables = []

    for char in expression:
        if char.isalpha() and char not in variables:
            variables.append(char)

    return variables
















def generate_combinations(variables):

    combinations = []

    rows = 2 ** len(variables)

    for i in range(rows):

        binary = format(i, f"0{len(variables)}b")

        row = []

        for bit in binary:
            row.append(int(bit))

        combinations.append(row)

    return combinations
















def create_values(variables, combination):

    values = {}

    for i in range(len(variables)):

        values[variables[i]] = combination[i]

    return values






















def calculate_outputs(expression, variables, combinations):

    outputs = []

    for combination in combinations:

        values = create_values(variables, combination)

        result = evaluate_expression(expression, values)

        outputs.append(result)

    return outputs















def generate_truth_table(expression):

    variables = extract_variables(expression)

    combinations = generate_combinations(variables)

    outputs = calculate_outputs(
        expression,
        variables,
        combinations
    )

    truth_table = []

    for i in range(len(combinations)):

        row = create_values(variables, combinations[i])

        row["Output"] = outputs[i]

        truth_table.append(row)

    return truth_table




















def extract_minterms(truth_table, variables):

    validate_truth_table(truth_table, variables)

    minterms = []

    for row in truth_table:

        if row["Output"] == 1:

            binary = ""

            for variable in variables:
                binary += str(row[variable])

            minterm = int(binary, 2)

            minterms.append(minterm)

    return minterms














def extract_maxterms(truth_table, variables):

    validate_truth_table(truth_table, variables)


    maxterms = []

    for row in truth_table:

        if row["Output"] == 0:

            binary = ""

            for variable in variables:
                binary += str(row[variable])

            maxterm = int(binary, 2)

            maxterms.append(maxterm)

    return maxterms
















def truth_table_to_sop(truth_table, variables):

    validate_truth_table(truth_table, variables)


    terms = []

    for row in truth_table:

        if row["Output"] == 1:

            literals = []

            for variable in variables:

                if row[variable] == 1:
                    literals.append(variable)

                else:
                    literals.append(variable + "'")

            term = "".join(literals)

            terms.append(term)

    if not terms:
        return "0"

    if not terms:
        return "0"

    return " + ".join(terms)











def truth_table_to_pos(truth_table, variables):


    validate_truth_table(truth_table, variables)

    terms = []

    for row in truth_table:

        if row["Output"] == 0:

            literals = []

            for variable in variables:

                if row[variable] == 0:
                    literals.append(variable)

                else:
                    literals.append(variable + "'")

            term = "(" + " + ".join(literals) + ")"

            terms.append(term)

    if not terms:
        return "1"

    return "".join(terms)



























def validate_truth_table(truth_table, variables):

    if not isinstance(truth_table, list) or not truth_table:
        raise ValueError("Truth table cannot be empty")

    if not variables:
        raise ValueError("Variables cannot be empty")

    for row in truth_table:

        if not isinstance(row, dict):
            raise ValueError("Each row must be a dictionary")

        for variable in variables:

            if variable not in row:
                raise ValueError(f"Missing variable: {variable}")

            value = row[variable]

            if type(value) is not int or value not in (0, 1):
                raise ValueError("Values must be integers 0 or 1")

        if "Output" not in row:
            raise ValueError("Missing Output")

        output = row["Output"]

        if type(output) is not int or output not in (0, 1):
            raise ValueError("Output must be 0 or 1")

    return True