import pandas as pd
sales_data = {
    "Product Name": [
        "Laptop",
        "Mouse",
        "Keyboard",
        "Headphones",
        "Monitor",
        "Printer",
        "USB Flash Drive"
    ],
    "Price": [
        25000,
        300,
        800,
        1500,
        5000,
        3500,
        250
    ],
    "Quantity Sold": [
        15,
        80,
        40,
        25,
        12,
        8,
        100
    ]
}
data_sales=pd.DataFrame(sales_data,index=["the first product","the second broduct","the third product","the fourd product","the fifth poduct","the sixth product","the seventh product"])
data_sales["Revenue"]=data_sales["Price"]*data_sales["Quantity Sold"]
print(data_sales)
Highest_selling_product=data_sales["Quantity Sold"].idxmax()
print(f"the Highest selling product : {data_sales.loc[Highest_selling_product,"Product Name"]}")
lowest_selling_product=data_sales["Quantity Sold"].idxmin()
print(f"the lowest selling product : {data_sales.loc[lowest_selling_product,"Product Name"]}")
Highest_Revenue=data_sales["Revenue"].max()
print(f"the Highest Revenue : {Highest_Revenue}")
Highest_Revenue_the_product=data_sales["Revenue"].idxmax()
print(f"Highest Revenue product : {data_sales.loc[Highest_Revenue_the_product,"Product Name"]}")
lowest_Revenue=data_sales["Revenue"].min()
print(f"the lowest Revenue : {lowest_Revenue}")
lowest_Revenue_product=data_sales["Revenue"].idxmin()
print(f"lowest Revenue product: {data_sales.loc[lowest_Revenue_product,"Product Name"]}")
Average_Quantity_Solde=data_sales["Quantity Sold"].mean()
print(f"the Average Quantity Sold : {Average_Quantity_Solde}")
Average_revenue=data_sales["Revenue"].mean()
print(f"the Average revenue : {Average_revenue}")
print(data_sales["Price"].sort_values())
DATA2=data_sales.sort_values(by="Price",ascending=True)
print(DATA2)
data_sales.to_csv("data_sales.csv",index=True)
DATA2.to_csv("DATA2.csv",index=True)


