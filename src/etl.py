import pandas as pd
from transformations import transform_orders,transform_customers,create_sales_summary


def extract():
    customers=pd.read_csv("data/customers_dirty.csv")
    orders=pd.read_csv("data/orders.csv")
    return customers,orders

def load(df):
    df.to_csv("output/customer_sales_summary.csv",index=False)
    

def main():
    customers,orders=extract()
    customers=transform_customers(customers)
    orders=transform_orders(orders)
    summary=create_sales_summary(customers,orders)
    load(summary)
    print("ETL pipeline execuated sucessfully")

if __name__=="__main__":
    main()


