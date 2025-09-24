import pandas as pd

def find_orders_within_range(df, minValue, maxValue, SortType=True):
    # Tính tổng giá trị theo OrderID
    order_totals = (
        df.groupby("OrderID")
        .apply(lambda x: (x["UnitPrice"] * x["Quantity"] * (1 - x["Discount"])).sum())
        .reset_index(name="Sum")
    )

    # Lọc theo điều kiện [minValue, maxValue]
    filtered_orders = order_totals[
        (order_totals["Sum"] >= minValue) & (order_totals["Sum"] <= maxValue)
    ]

    # Sắp xếp theo SortType (True = tăng dần, False = giảm dần)
    filtered_orders = filtered_orders.sort_values(by="Sum", ascending=SortType).reset_index(drop=True)

    return filtered_orders

df = pd.read_csv("../datasets/SalesTransactions.csv")

minValue = float(input("Nhập giá trị min: "))
maxValue = float(input("Nhập giá trị max: "))
sortType = input("Nhập SortType (True/False): ").strip().lower() == "true"

result = find_orders_within_range(df, minValue, maxValue, sortType)
print("Kết quả:")
print(result)
