import sys
from pathlib import Path

from helpers.files import merge_data, read_csv
from helpers.stock import update_stock

print ("Running the Code")

def main():
    base_dir = Path(__file__).parent
    stock_data = read_csv(base_dir / "data/stock_data.csv")
    sales_data = read_csv(base_dir / "data/sales_data.csv")
    
    if not stock_data or not sales_data:
        print("Failed to load data. Exiting.")
        return 1
    
    merged_data = merge_data(stock_data, sales_data)
    # processed_data = update_stock(merged_data)



if __name__ == "__main__":
    sys.exit(main())