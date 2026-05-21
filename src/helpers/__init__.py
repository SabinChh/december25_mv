import csv
import os

def read_csv(filename):
    with open(filename, 'r') as file:
        data_reader = csv.reader(file)
        data = [[int(item) if item.isnumeric() else item for item in row] for row in data_reader]
    return data

def merge_data(list1, list2):
    combined_list = []
    joined_ids = []
    for row in list1:
        for row2 in list2:
            if row[0] == row2[0] and row[0] not in joined_ids:
                combined_list.append(row + row2[1:])
                joined_ids.append(row[0])
        if row[0] not in joined_ids:
            combined_list.append(row)
            joined_ids.append(row[0])
    return combined_list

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

def write_data(data):
    date = data[1][-1].replace('/','_')
    with open(f'src/data/stock_data_{date}.csv', 'w+', newline='') as stock_file:
        fieldnames = ['product_id', 'manufacturer_name', 'quantity_in_stock', 'supplier_contact',
                      'last_stock_update', 'price_per_unit', 'category', 'location_in_warehouse', 'reorder_threshold']
        stock_writer = csv.DictWriter(stock_file, fieldnames=fieldnames)
        stock_writer.writeheader()
        for item in data[1:]:
            stock_writer.writerow({'product_id' : item[0], 'manufacturer_name' : item[1],'quantity_in_stock' : item[2],
                                   'supplier_contact' : item[3], 'last_stock_update' : item[4],
                                   'price_per_unit': item[5], 'category' : item[6], 'location_in_warehouse' : item[7], 
                                   'reorder_threshold': item[8]})