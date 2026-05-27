def update_stock(input_list):
    for row in input_list[1:]:
        if len(row) == 11:
            row[2] = int(row[2]) - int(row[-2])
            row[4] = row[-1]
    return input_list