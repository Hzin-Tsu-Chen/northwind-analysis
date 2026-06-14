-- 北風資料庫商業分析 - SQL 版本
-- 對應 analysis.py 的 Q1~Q6，用純 SQL 重寫

-- Q1：每個產品類別有幾項產品？
-- SELECT c.CategoryName, COUNT(*) AS "種類數"
-- FROM Products p
-- JOIN Categories c ON p.CategoryID = c.CategoryID
-- GROUP BY c.CategoryName;

-- Q2
-- SELECT Top 5 ProductName, UnitsInStock
-- FROM Products
-- ORDER BY UnitsInStock

-- Q3
-- SELECT CustomerID, COUNT(*) AS 訂單數
-- FROM Orders
-- Group BY CustomerID
-- ORDER BY COUNT(*) Desc;

-- Q4
-- SELECT SUM(UnitPrice * Quantity) AS 總營收
-- FROM [Order Details];

-- Q5
-- SELECT TOP 10 cu.Country, SUM(od.UnitPrice * od.Quantity) AS 營收
-- FROM Orders o
-- JOIN [Order Details] od ON o.OrderID = od.OrderID
-- JOIN Customers cu ON o.CustomerID = cu.CustomerID
-- GROUP BY cu.Country
-- ORDER BY 營收 DESC;

SELECT FORMAT(o.OrderDate, 'yyyy-MM') AS 月份, SUM(od.UnitPrice * od.Quantity) AS 營收
FROM Orders o
JOIN [Order Details] od ON o.OrderID = od.OrderID
GROUP BY FORMAT(o.OrderDate, 'yyyy-MM')
ORDER BY 月份;

