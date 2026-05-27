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
