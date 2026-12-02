# creating transformation reusable funtion(moduler)
import pandas as pd


def transform_customers(df):
    df['city']=df['city'].fillna('unkown')
    df['name']=df['name'].fillna('missing name')
    df['email']=df['email'].fillna("noemail@gmail.com")
    df['name']=df['name'].str.strip()
    return df

def transform_orders(df):
    df["amount"]=pd.to_numeric(df["amount"].astype(float),errors="coerce") # coerce return nan if data is not numrierc 
    df.dropna(subset=["amount"],inplace=True)  # this will drop the nan got form above 
    return df

def create_sales_summary(customers,orders):
    summary=pd.merge(customers,orders,on="customer_id", how="inner")
    return summary

    


def calculate_sales_summary(df):
    return(df.groupby(
        ["customer_id","name"])["amount"]
        .sum()
        .reset_index()
        )

