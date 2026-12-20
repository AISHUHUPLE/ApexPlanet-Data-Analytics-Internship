-- ApexPlanet Data Analytics Internship
-- Task 2: Exploratory Data Analysis & Business Intelligence

-- 1. Total revenue by product
SELECT Product, SUM(Total_Sales) AS Total_Revenue
FROM sales
GROUP BY Product
ORDER BY Total_Revenue DESC;

-- 2. Total revenue by city
SELECT City, SUM(Total_Sales) AS Total_Revenue
FROM sales
GROUP BY City
ORDER BY Total_Revenue DESC;

-- 3. Total quantity sold by category
SELECT Category, SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Category
ORDER BY Total_Quantity DESC;

-- 4. Top 10 customers by spending
SELECT Customer_ID, Customer_Name,
       SUM(Total_Sales) AS Total_Spending
FROM sales
GROUP BY Customer_ID, Customer_Name
ORDER BY Total_Spending DESC
LIMIT 10;

-- 5. Average sales by product
SELECT Product, AVG(Total_Sales) AS Average_Sales
FROM sales
GROUP BY Product
ORDER BY Average_Sales DESC;

-- 6. Unique customers by city (JOIN)
SELECT c.City, COUNT(DISTINCT c.Customer_ID) AS Unique_Customers
FROM sales s
JOIN customers c
ON s.Customer_ID = c.Customer_ID
GROUP BY c.City
ORDER BY Unique_Customers DESC;

-- 7. Monthly revenue trend
SELECT strftime('%Y-%m', Order_Date) AS Month,
       SUM(Total_Sales) AS Monthly_Revenue
FROM sales
GROUP BY strftime('%Y-%m', Order_Date)
ORDER BY Month;
