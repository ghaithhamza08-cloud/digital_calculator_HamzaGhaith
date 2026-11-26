from itertools import combinations













def validate_kmap_inputs(variables, minterms):

    if len(variables) not in (2, 3, 4):
        raise ValueError("K-Map supports 2, 3, or 4 variables")

    max_minterm = (2 ** len(variables)) - 1

    for minterm in minterms:

        if type(minterm) is not int:
            raise ValueError("Minterms must be integers")

        if minterm < 0 or minterm > max_minterm:
            raise ValueError("Invalid minterm")

    return True









def generate_kmap_2_variables(minterms):

    validate_kmap_inputs(["A", "B"], minterms)

    kmap = [
        [0, 0],
        [0, 0]
    ]

    for minterm in minterms:

        if minterm == 0:
            kmap[0][0] = 1

        elif minterm == 1:
            kmap[0][1] = 1

        elif minterm == 2:
            kmap[1][0] = 1

        elif minterm == 3:
            kmap[1][1] = 1

    return kmap










def generate_kmap_3_variables(minterms):

    validate_kmap_inputs(["A", "B", "C"], minterms)

    kmap = [
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]

    positions = {
        0: (0, 0),
        1: (0, 1),
        3: (0, 2),
        2: (0, 3),
        4: (1, 0),
        5: (1, 1),
        7: (1, 2),
        6: (1, 3)
    }

    for minterm in minterms:

        row, column = positions[minterm]

        kmap[row][column] = 1

    return kmap













def generate_kmap_4_variables(minterms):

    validate_kmap_inputs(["A", "B", "C", "D"], minterms)

    kmap = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]

    positions = {
        0: (0, 0),
        1: (0, 1),
        3: (0, 2),
        2: (0, 3),

        4: (1, 0),
        5: (1, 1),
        7: (1, 2),
        6: (1, 3),

        12: (2, 0),
        13: (2, 1),
        15: (2, 2),
        14: (2, 3),

        8: (3, 0),
        9: (3, 1),
        11: (3, 2),
        10: (3, 3)
    }

    for minterm in minterms:

        row, column = positions[minterm]

        kmap[row][column] = 1

    return kmap































def get_adjacent_cells(kmap, row, column):

    rows = len(kmap)
    columns = len(kmap[0])

    if row < 0 or row >= rows:
        raise ValueError("Invalid row")

    if column < 0 or column >= columns:
        raise ValueError("Invalid column")

    adjacent = [
        ((row - 1) % rows, column),
        ((row + 1) % rows, column),
        (row, (column - 1) % columns),
        (row, (column + 1) % columns)
    ]

    result = []

    for position in adjacent:

        if position not in result:
            result.append(position)

    return result



























def get_group_neighbors(kmap, group):

    neighbors = []

    for row, column in group:

        adjacent = get_adjacent_cells(kmap, row, column)

        for position in adjacent:

            r, c = position

            if position not in group and kmap[r][c] == 1:

                if position not in neighbors:
                    neighbors.append(position)

    return neighbors













def generate_groups(kmap):

    rows = len(kmap)
    columns = len(kmap[0])

    groups = []
    checked_groups = set()

    row_sizes = [1, 2, 4]
    column_sizes = [1, 2, 4]

    for height in row_sizes:

        if height > rows:
            continue

        for width in column_sizes:

            if width > columns:
                continue

            for start_row in range(rows):

                for start_column in range(columns):

                    group = []

                    for i in range(height):

                        for j in range(width):

                            row = (start_row + i) % rows
                            column = (start_column + j) % columns

                            group.append((row, column))

                    group_key = frozenset(group)

                    if group_key in checked_groups:
                        continue

                    checked_groups.add(group_key)

                    if all(kmap[r][c] in (1, "X") for r, c in group):
                        groups.append(group)

    return groups











def select_best_groups(kmap):

    groups = generate_groups(kmap)

    required_cells = {
        (row, column)
        for row in range(len(kmap))
        for column in range(len(kmap[0]))
        if kmap[row][column] == 1
    }

    if not required_cells:
        return []

    groups = [
        group for group in groups
        if any(cell in required_cells for cell in group)
    ]

    best_selection = None
    best_cost = None

    for count in range(1, len(groups) + 1):

        for selection in combinations(groups, count):

            covered_cells = set()

            for group in selection:
                covered_cells.update(group)

            if not required_cells.issubset(covered_cells):
                continue

            total_literals = sum(
                len(kmap) + (len(kmap[0]) == 4) - (len(group).bit_length() - 1)
                for group in selection
            )

            cost = (
                count,
                total_literals,
                tuple(sorted(tuple(sorted(group)) for group in selection))
            )

            if best_cost is None or cost < best_cost:
                best_cost = cost
                best_selection = selection

        if best_selection is not None:
            break

    if best_selection is None:
        raise ValueError("Unable to cover all 1-cells")

    return list(best_selection)
























def group_to_term(kmap, group, variables):

    rows = len(kmap)
    columns = len(kmap[0])

    if len(variables) == 2:
        row_labels = ["0", "1"]
        column_labels = ["0", "1"]

    elif len(variables) == 3:
        row_labels = ["0", "1"]
        column_labels = ["00", "01", "11", "10"]

    elif len(variables) == 4:
        row_labels = ["00", "01", "11", "10"]
        column_labels = ["00", "01", "11", "10"]

    else:
        raise ValueError("Invalid number of variables")

    if len(row_labels) != rows or len(column_labels) != columns:
        raise ValueError("K-Map dimensions do not match variables")

    binary_values = []

    for row, column in group:

        binary = row_labels[row] + column_labels[column]

        binary_values.append(binary)

    term = ""

    for i, variable in enumerate(variables):

        bits = {binary[i] for binary in binary_values}

        if bits == {"0"}:
            term += variable + "'"

        elif bits == {"1"}:
            term += variable

    return term if term else "1"






















def generate_sop(kmap, variables):

    groups = select_best_groups(kmap)

    if not groups:
        return "0"

    terms = []

    for group in groups:

        term = group_to_term(kmap, group, variables)

        if term not in terms:
            terms.append(term)

    if "1" in terms:
        return "1"

    return " + ".join(terms)







def generate_pos(kmap, variables):

    rows = len(kmap)
    columns = len(kmap[0])

    inverted_kmap = []

    for row in range(rows):

        new_row = []

        for column in range(columns):

            value = kmap[row][column]

            if value == "X":
                new_row.append("X")
            else:
                new_row.append(1 - value)
        inverted_kmap.append(new_row)

    groups = select_best_groups(inverted_kmap)

    if not groups:
        return "1"

    clauses = []

    for group in groups:

        term = group_to_term(
            inverted_kmap,
            group,
            variables
        )

        if term == "1":
            return "0"

        literals = []

        for variable in variables:

            if variable + "'" in term:
                literals.append(variable)
            elif variable in term:
                literals.append(variable + "'")

        clause = "(" + " + ".join(literals) + ")"

        clauses.append(clause)

    return "".join(clauses)


















def validate_kmap(kmap, variables):

    if not isinstance(variables, list):
        raise ValueError("Variables must be a list")

    if len(variables) not in (2, 3, 4):
        raise ValueError("K-Map supports 2, 3, or 4 variables")

    if len(set(variables)) != len(variables):
        raise ValueError("Variables must be unique")

    if not isinstance(kmap, list):
        raise ValueError("K-Map must be a list")

    expected_rows = {
        2: 2,
        3: 2,
        4: 4
    }

    expected_columns = {
        2: 2,
        3: 4,
        4: 4
    }

    if len(kmap) != expected_rows[len(variables)]:
        raise ValueError("Invalid number of rows")

    for row in kmap:

        if not isinstance(row, list):
            raise ValueError("Each row must be a list")

        if len(row) != expected_columns[len(variables)]:
            raise ValueError("Invalid number of columns")

        for value in row:

            if value not in (0, 1, "X") or type(value) not in (int, str):
                raise ValueError("K-Map values must be 0, 1, or X")
    return True







def generate_kmap(variables, minterms):

    validate_kmap_inputs(variables, minterms)

    if len(variables) == 2:
        return generate_kmap_2_variables(minterms)

    elif len(variables) == 3:
        return generate_kmap_3_variables(minterms)

    elif len(variables) == 4:
        return generate_kmap_4_variables(minterms)


