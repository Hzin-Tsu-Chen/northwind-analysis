# 北風資料庫商業數據分析

對 Northwind（北風）資料庫進行多角度商業分析，**同時提供 SQL 與 Python (pandas) 兩種實作版本**，並以 matplotlib 視覺化。

## 專案內容

針對 SQL Server 的 Northwind 資料庫，回答 6 個有商業意義的分析問題。每個問題都用兩種方式實作：

- **SQL 版**（`queries.sql`）— 直接在資料庫端用 JOIN / GROUP BY / 彙總查詢
- **Python 版**（`analysis.py`）— 匯出 CSV 後用 pandas 做 ETL 分析與視覺化

## 分析項目（SQL ↔ pandas 對照）

| # | 分析問題 | SQL 寫法 | pandas 寫法 |
|---|---|---|---|
| Q1 | 每個產品類別有幾項產品 | JOIN + GROUP BY + COUNT | merge + groupby + count |
| Q2 | 庫存最低的前 5 個產品 | TOP + ORDER BY | sort_values + head |
| Q3 | 每個客戶下了幾筆訂單 | GROUP BY + COUNT | groupby + count |
| Q4 | 總營收 | SUM(單價 × 數量) | 計算欄位 + sum |
| Q5 | 各國營收排名 | 三表 JOIN + GROUP BY | merge + groupby |
| Q6 | 月份營收趨勢 | FORMAT 日期 + GROUP BY | to_period 日期 + groupby |

## 視覺化結果

### 各國營收（前 10 名）
![各國營收](chart_country.png)

### 月份營收趨勢
![月份趨勢](chart_trend.png)

## 使用技術

- **SQL Server** — JOIN、GROUP BY、彙總查詢、日期格式化、多表關聯
- **Python / pandas** — 資料讀取、清理、分組統計、多表合併
- **matplotlib** — 長條圖、折線圖視覺化

## 如何執行

**SQL 版**：在 SQL Server 的 Northwind 資料庫執行 `queries.sql`

**Python 版**：
```bash
pip install pandas matplotlib
python3 analysis.py
```

執行後會在 console 印出 6 項分析結果，並產生兩張圖表。

## 檔案說明

| 檔案 | 說明 |
|---|---|
| `queries.sql` | SQL 版分析，6 個查詢 |
| `analysis.py` | Python 版分析，6 項分析 + 2 張圖表 |
| `products.csv` / `orders.csv` / `customers.csv` | 從 Northwind 匯出的資料 |
