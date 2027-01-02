import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("nifty_gold_prices.csv", parse_dates=["Date"])
df["RATIO"]= df["NIFTY"] / df["GOLD"]

plt.plot(df["Date"],df["RATIO"])
plt.title("Nifty / Gold Ratio")
plt.xlabel("Year")
plt.ylabel("Nifty price ÷ Gold price")
plt.show()