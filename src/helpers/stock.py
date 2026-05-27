import csv
import os


def update_stock(input_list):
    for row in input_list[1:]:
        if len(row) == 11:
            row[2] = int(row[2]) - int(row[-2])
            row[4] = row[-1]
    return input_list


def check_stock_levels(input_list):
    low_stock = []
    low_stock.append(input_list[0])
    with open(f'src/data/reorder.csv', 'w+', newline='') as reorder_file:
        fieldnames = ['product_id', 'date']
        reorder_writer = csv.DictWriter(reorder_file, fieldnames=fieldnames)
        reorder_writer.writeheader()
        for row in input_list[1:]:
            if int(row[2]) < 0:
                print(f'Product {row[0]} is out of stock.')
                reorder_writer.writerow({'product_id' : row[0], 'date' : row[-1]})
                low_stock.append(row)
    print(low_stock)
    if len(low_stock) == 1:
        os.remove(f'src/data/reorder.csv')
    return low_stock    