import pandas as pd
import matplotlib.pyplot as plt

# carica dataset
df = pd.read_csv("sales.csv")

# crea colonna revenue (fatturato)
df["revenue"] = df["quantity"] * df["price"]

print("\n📊 DATI:")
print(df)

# 💰 fatturato totale
total_revenue = df["revenue"].sum()
print("\n💰 Fatturato totale:", total_revenue)

# 📦 prodotti più venduti
top_products = df.groupby("product")["quantity"].sum()
print("\n📦 Prodotti più venduti:")
print(top_products)

# 📈 grafico
top_products.plot(kind="bar")
plt.title("Prodotti più venduti")
plt.ylabel("Quantità venduta")
plt.show()
