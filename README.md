# Retail Store Management System

## 1. Project Overview

The Retail Store Management System is a database-driven application developed using Python and MariaDB. It is designed to manage retail store information, including products, categories, suppliers, customers, and sales transactions.

The application allows users to retrieve information, manage product records, and analyse sales data through SQL queries.

## 2. Technologies Used

- Python
- MariaDB
- MySQL Connector for Python
- DBeaver
- Visual Studio Code
- Git and GitHub

## 3. Database Structure

The database is named `retail_store_db` and contains six relational tables:

1. **categories** – Stores product categories.
2. **suppliers** – Stores supplier information.
3. **customers** – Stores customer details.
4. **products** – Stores product information, prices, categories, and suppliers.
5. **sales** – Stores sales transactions and customer references.
6. **sale_details** – Stores individual products, quantities, and subtotals within sales.

The database uses primary keys and foreign keys to maintain relationships and referential integrity.

The Entity Relationship Diagram is available in the `diagrams` folder.

## 4. Main Features

- View all products.
- View customer information.
- View sales transactions.
- View individual sale details.
- Generate customer sales summaries.
- Identify best-selling products.
- Calculate overall sales statistics.
- Add new products.
- Update existing products.
- Delete products.

## 5. SQL Operations

The project demonstrates:

- INSERT – Add new product records.
- SELECT – Retrieve database information.
- UPDATE – Modify existing product records.
- DELETE – Remove product records.
- JOIN – Retrieve related information from multiple tables.
- Aggregate functions – Calculate totals, averages, and