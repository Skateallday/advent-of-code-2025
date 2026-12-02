def index():
    with open("data.txt", "r") as f:
        ranges_input = f.read().splitlines()
    
    final_row = ranges_input[-1]          # last line as string


    ranges_input = [list(line) for line in ranges_input]


    # 1) Find operator positions
    col_starts = []
    operators = []

    for i, ch in enumerate(final_row):
        if ch in ["+", "*"]:
            col_starts.append(i)
            operators.append(ch)

    # 2) Build column ranges
    col_ranges = []

    for idx, start_col in enumerate(col_starts):
        
        if idx < len(col_starts) - 1:
            finish_col = col_starts[idx + 1] - 1
        else:
            finish_col = len(final_row) -1
        col_ranges.append((start_col, finish_col))


    all_problems = []

    for (start_col, finish_col) in col_ranges:
        column_values = []

        for col_index in range(finish_col, start_col -1, -1):
            digits_in_col = []

            for row in ranges_input[:-1]:
                ch = row[col_index]

                if ch.isdigit():
                    digits_in_col.append(ch)
            
            if digits_in_col:
                number = int("".join(digits_in_col))
                column_values.append(number)

        all_problems.append(column_values)              
                
                
    print("col values: ", all_problems)

    all_final_sums = []

    for final_index in range(len(all_problems)):
        col_number_val = all_problems[final_index]
        operator = operators[final_index]

        if operator == '*':
            sum = 1
        elif operator == '+':
            sum = 0
        
        for num in col_number_val:
            if operator == '*':
                sum = sum * num
            elif operator =='+':
                sum = sum + num
        
        all_final_sums.append(sum)
        print(all_final_sums)
    grand_total = 0

    for result in all_final_sums:
        grand_total = grand_total + result
        print(grand_total)

index()
