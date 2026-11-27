# creating transformation reusable funtion(moduler)

def calculate_sales_summary(df):
    return(df.groupby(
        ["customer_id","name"])["amount"]
        .sum()
        .reset_index()
        )