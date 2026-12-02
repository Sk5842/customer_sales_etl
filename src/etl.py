import pandas as pd
# importing neccesary user_module 
from transformations import transform_orders,transform_customers,create_sales_summary
import logging  # this library is used to to mentain/record logs
logging.basicConfig(level=logging.INFO)


def extract():  #fuction designed to get data from source
    logging.info("Extracting data")
    try:         # error handling 
        customers=pd.read_csv("data/customers_dirty.csv")
        if customers.empty:   #Data validation
            print("File is empty")
        logging.info("customers_dirty data extracted")
    except FileNotFoundError:   # to custom output we used filenotfounderror else every error handle in exception
        print("File not Found")
    except Exception as e:
        print(e)

    try:
        orders=pd.read_csv("data/orders.csv")
        logging.info("orders data extracted")
    except FileNotFoundError:
        print("File not Found")
    except Exception as e:
        print(e)
    
    return customers,orders

def load(df): #fuction designed to save data in desired location
    df.to_csv("output/customer_sales_summary.csv",index=False)
    logging.info("Customer_sales_summary saved sucessfully")

def main():  # this is mainly orchestration where all flow are desingned :  
    customers,orders=extract()
    customers=transform_customers(customers)
    orders=transform_orders(orders)
    summary=create_sales_summary(customers,orders)
    load(summary)



if __name__=="__main__":     # this method used to run all things inside the main()
    main()


