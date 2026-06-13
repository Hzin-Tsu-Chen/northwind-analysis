# 北風資料庫商業數據分析

使用 Python + pandas 對 Northwind（北風）資料庫進行多角度商業分析，並以 matplotlib 視覺化。

## 專案內容

從 SQL Server 的 Northwind 資料庫匯出產品、訂單、客戶三張表，透過 ETL 流程（讀取 → 處理 → 分析 → 輸出）回答 6 個有商業意義的問題。

## 分析項目

| # | 分析問題 | 使用技術 |
|---|---|---|
| Q1 | 每個產品類別有幾項產品 | groupby + count |
| Q2 | 庫存最低的前 5 個產品 | sort_values |
| Q3 | 每個客戶下了幾筆訂單 | groupby + count |
| Q4 | 總營收 | 計算欄位（單價 × 數量）|
| Q5 | 各國營收排名 | merge 多表合併 + groupby |
| Q6 | 月份營收趨勢 | 日期處理 + groupby |

## 視覺化結果

### 各國營收（前 10 名）
![各國營收](chart_country.png)

### 月份營收趨勢
![月份趨勢](chart_trend.png)

## 使用技術

- **Python / pandas** — 資料讀取、清理、分組統計、多表合併
- **matplotlib** — 長條圖、折線圖視覺化
- **SQL Server** — 原始資料來源（Northwind 資料庫）

## 如何執行

```bash
pip install pandas matplotlib
python3 analysis.py
```

執行後會在 console 印出 6 項分析結果，並產生 `chart_country.png` 和 `chart_trend.png` 兩張圖表。

## 檔案說明

| 檔案 | 說明 |
|---|---|
| `analysis.py` | 主程式，6 項分析 + 2 張圖表 |
| `products.csv` | 產品資料 |
| `orders.csv` | 訂單明細資料 |
| `customers.csv` | 客戶資料 |
