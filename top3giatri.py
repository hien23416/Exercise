import pandas as pd

def top3_best_selling_products(df):
    product_sales = (
        df.groupby("ProductID")
        .apply(lambda x: (x["UnitPrice"] * x["Quantity"] * (1 - x["Discount"])).sum())
        .reset_index(name="TotalSales")
    )

    top3_products = product_sales.sort_values(by="TotalSales", ascending=False).head(3).reset_index(drop=True)

    return top3_products


df = pd.read_csv("../datasets/SalesTransactions.csv")
result = top3_best_selling_products(df)
print("Top 3 sản phẩm bán chạy nhất:")
print(result)
