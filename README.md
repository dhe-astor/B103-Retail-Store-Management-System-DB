# Retail Store Management System

## 1. Project Overview

The Retail Store Management System is a database-driven application developed using Python and MariaDB. The project is designed to manage essential retail store operations, including product information, categories, suppliers, customers, and sales transactions.

The system provides an interactive menu through which users can retrieve information, manage product records, and generate sales reports using SQL queries.

The main objective of this project is to demonstrate the design and implementation of a relational database system with appropriate relationships, constraints, and SQL operations.

## 2. Technologies Used

- **Python** – Application development.
- **MariaDB** – Relational database management system.
- **MySQL Connector for Python** – Database connectivity.
- **DBeaver** – Database management and ER diagram creation.
- **Visual Studio Code** – Development environment.
- **Git and GitHub** – Version control and project hosting.

## 3. Database Structure

The database is named `retail_store_db` and consists of six relational tables:

| Table | Description |
|---|---|
| categories | Stores product categories. |
| suppliers | Stores supplier information. |
| customers | Stores customer details. |
| products | Stores product names, prices, stock quantities, and related category and supplier IDs. |
| sales | Stores sales transactions and customer references. |
| sale_details | Stores products, quantities, unit prices, and subtotals for each sale. |

The database uses primary keys and foreign keys to establish relationships and maintain referential integrity.

The database schema is designed to reduce unnecessary data duplication and maintain consistency between related records.

The Entity Relationship Diagram (ERD), showing all six tables and their relationships, is available in the `diagrams` folder.

## 4. Main Features

The application provides the following functionality:

- View all products.
- View customer information.
- View sales transactions.
- View individual sale details.
- Generate customer sales summaries.
- Identify best-selling products.
- Calculate overall sales statistics.
- Add new products.
- Update existing product information.
- Delete products.

## 5. SQL Operations

The project demonstrates the following SQL operations:

- **INSERT** – Add new product records.
- **SELECT** – Retrieve information from database tables.
- **UPDATE** – Modify existing product information.
- **DELETE** – Remove product records.
- **JOIN** – Retrieve related information from multiple tables.
- **Aggregate Functions** – Calculate sales totals, averages, minimums, and maximums.
- **GROUP BY and ORDER BY** – Organise and analyse sales information.

Foreign key constraints prevent invalid references between related tables and help protect database consistency.

## 6. Project Structure

```text
B103_Project/
│
├── database/
│   ├── connection.py
│   └── queries.py
│
├── diagrams/
│   └── ER_Diagram.png
│
├── sql/
│   └── retail_store.sql
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## 7. Installation and Setup

### Prerequisites

Before running the application, make sure the following software is installed:

- Python 3
- MariaDB Server
- DBeaver (recommended for database management)
- Git

### Step 1: Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/dhe-astor/B103-Retail-Store-Management-System-DB.git
```

Navigate into the project directory:

```bash
cd B103-Retail-Store-Management-System-DB
```

### Step 2: Install Dependencies

Install the required Python package:

```bash
pip install -r requirements.txt
```

### Step 3: Create the Database

Open the `sql/retail_store.sql` file in DBeaver or another MariaDB-compatible SQL editor.

Execute the database creation and table definition statements to create the database structure.

The SQL file also contains example queries for retrieving and analysing database information.

**Note:** The SQL schema script creates the tables but does not contain the original sample records. Sample data must be inserted separately if starting with an empty database.

### Step 4: Configure Database Connection

Open:

```text
database/connection.py
```

Configure the connection settings to match your local MariaDB installation, including:

- Host
- Port
- Username
- Password
- Database name (`retail_store_db`)

Do not publish your database password or other private credentials to GitHub.

## 8. Running the Application

After configuring the database connection, run the following command from the project directory:

```bash
python main.py
```

The application displays an interactive menu that allows users to select different operations.

Users can follow the menu instructions to view records, generate reports, and manage product information.

## 9. Example Usage

The application supports operations such as:

**Viewing Products**

Displays available products and their associated information.

**Adding a Product**

Allows users to enter a product name, category ID, supplier ID, and price.

**Updating a Product**

Allows users to modify an existing product's name and price.

**Deleting a Product**

Allows users to remove a product record, subject to database foreign key constraints.

**Generating Sales Reports**

Displays customer sales summaries, best-selling products, and overall sales statistics.

## 10. Repository and Demonstration

**GitHub Repository:**

https://github.com/dhe-astor/B103-Retail-Store-Management-System-DB

**Video Demonstration:**

[Insert your 3–5 minute demonstration video link here.]

## 11. Project Conclusion

This project demonstrates the development of a relational database system for a retail store using Python and MariaDB.

It applies database concepts such as primary keys, foreign keys, table relationships, constraints, SQL queries, joins, and aggregate functions.

The project also provides practical experience in connecting a Python application to a relational database and managing structured information.

Possible future improvements include implementing user authentication, automatic stock updates after sales, inventory alerts, and additional sales reporting features.