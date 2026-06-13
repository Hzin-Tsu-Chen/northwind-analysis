import pandas as pd
import matplotlib.pyplot as plt

# ── 讀取資料（ETL 的 E：Extract）──
products = pd.read_csv('products.csv')
orders = pd.read_csv('orders.csv')
customers = pd.read_csv('customers.csv')

# ── Q1：每個產品類別有幾項產品 ──
q1 = products.groupby('CategoryName')['ProductName'].count()
print('=== Q1 每個類別的產品數 ===')
print(q1)

# ── Q2：庫存最低的前 5 個產品 ──
q2 = products[['ProductName', 'UnitsInStock']].sort_values('UnitsInStock').head(5)
print('\n=== Q2 庫存最低的 5 個產品 ===')
print(q2)

# ── Q3：每個客戶下了幾筆訂單 ──
q3 = orders.groupby('CustomerID')['OrderID'].count().sort_values(ascending=False)
print('\n=== Q3 各客戶訂單數（前 10）===')
print(q3.head(10))

# ── Q4：總營收（先算出每筆訂單的營收）──
orders['Revenue'] = orders['UnitPrice'] * orders['Quantity']
print('\n=== Q4 總營收 ===')
print(orders['Revenue'].sum())

# ── Q5：各國營收（merge 合併兩張表）──
merged = orders.merge(customers, on='CustomerID')
q5 = merged.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)
print('\n=== Q5 各國營收（前 10）===')
print(q5)

# ── Q6：月份營收趨勢（日期處理）──
orders['OrderDate'] = pd.to_datetime(orders['OrderDate'])
orders['Month'] = orders['OrderDate'].dt.to_period('M')
q6 = orders.groupby('Month')['Revenue'].sum()
print('\n=== Q6 月份營收趨勢 ===')
print(q6)

# ── 圖表 1：各國營收長條圖 ──
q5.plot(kind='bar')
plt.title('Top 10 Countries by Revenue')
plt.tight_layout()
plt.savefig('chart_country.png')
plt.clf()  # 清空畫布，避免兩張圖疊在一起

# ── 圖表 2：月份營收趨勢折線圖 ──
q6.plot(kind='line')
plt.title('Monthly Revenue Trend')
plt.tight_layout()
plt.savefig('chart_trend.png')

print('\n兩張圖表已存檔')
