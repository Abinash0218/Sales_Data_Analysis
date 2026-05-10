import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales_dataset.csv")
category_sales=df.groupby("Category")["TotalSales"].sum()/1000
category_sales.plot(kind='bar', edgecolor='white', figsize=(8,5), color=['green','pink','yellow','blue'])
plt.title("Total Sales by Category", fontsize=14, fontweight='bold')
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("chart")
plt.show()
print("Done! Chart saved as chat.png")