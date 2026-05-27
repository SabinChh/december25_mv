from helpers import read_csv, merge_data
import sys

def main():
    stock_data = read_csv("src/data/stock_data.csv")
    sales_data = read_csv("src/data/sales_data.csv")
    merged_data = merge_data(stock_data, sales_data)
    print(merged_data)
    return 0

if __name__ == "__main__":
    sys.exit(main())