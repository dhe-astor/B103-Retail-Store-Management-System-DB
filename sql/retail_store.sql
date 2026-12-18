
-- =========================================================
-- RETAIL STORE MANAGEMENT SYSTEM
-- Database Schema and Example Queries
-- DBMS: MariaDB
-- =========================================================

CREATE DATABASE IF NOT EXISTS retail_store_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_uca1400_ai_ci;

USE retail_store_db;

-- 1. CATEGORIES
CREATE TABLE IF NOT EXISTS categories (
    category_id INT(11) NOT NULL AUTO_INCREMENT,
    category_name VARCHAR(100) NOT NULL,
    description VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (category_id)
) ENGINE=InnoDB AUTO_INCREMENT=6
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- 2. SUPPLIERS
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INT(11) NOT NULL AUTO_INCREMENT,
    supplier_name VARCHAR(100) NOT NULL,
    contact_person VARCHAR(100) DEFAULT NULL,
    phone VARCHAR(20) DEFAULT NULL,
    email VARCHAR(100) DEFAULT NULL,
    address VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (supplier_id)
) ENGINE=InnoDB AUTO_INCREMENT=6
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- 3. CUSTOMERS
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT(11) NOT NULL AUTO_INCREMENT,
    customer_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) DEFAULT NULL,
    email VARCHAR(100) DEFAULT NULL,
    address VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (customer_id)
) ENGINE=InnoDB AUTO_INCREMENT=6
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- 4. PRODUCTS
CREATE TABLE IF NOT EXISTS products (
    product_id INT(11) NOT NULL AUTO_INCREMENT,
    product_name VARCHAR(100) NOT NULL,
    category_id INT(11) NOT NULL,
    supplier_id INT(11) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT(11) NOT NULL DEFAULT 0,
    expiry_date DATE DEFAULT NULL,
    PRIMARY KEY (product_id),
    KEY fk_product_category (category_id),
    KEY fk_product_supplier (supplier_id),
    CONSTRAINT fk_product_category
        FOREIGN KEY (category_id)
        REFERENCES categories (category_id),
    CONSTRAINT fk_product_supplier
        FOREIGN KEY (supplier_id)
        REFERENCES suppliers (supplier_id)
) ENGINE=InnoDB AUTO_INCREMENT=24
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- 5. SALES
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT(11) NOT NULL AUTO_INCREMENT,
    customer_id INT(11) NOT NULL,
    sale_date DATETIME DEFAULT CURRENT_TIMESTAMP(),
    total_amount DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (sale_id),
    KEY customer_id (customer_id),
    CONSTRAINT fk_sales_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers (customer_id)
) ENGINE=InnoDB AUTO_INCREMENT=6
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- 6. SALE DETAILS
CREATE TABLE IF NOT EXISTS sale_details (
    sale_detail_id INT(11) NOT NULL AUTO_INCREMENT,
    sale_id INT(11) NOT NULL,
    product_id INT(11) NOT NULL,
    quantity INT(11) NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (sale_detail_id),
    KEY fk_sale_details_products (product_id),
    KEY fk_sale_details_sales (sale_id),
    CONSTRAINT fk_sale_details_products
        FOREIGN KEY (product_id)
        REFERENCES products (product_id),
    CONSTRAINT fk_sale_details_sales
        FOREIGN KEY (sale_id)
        REFERENCES sales (sale_id)
) ENGINE=InnoDB AUTO_INCREMENT=11
  DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;


-- =========================================================
-- SQL QUERIES
-- =========================================================

-- 1. View all products with category and supplier names
SELECT
    p.product_id,
    p.product_name,
    c.category_name,
    s.supplier_name,
    p.price,
    p.stock_quantity
FROM products p
JOIN categories c ON p.category_id = c.category_id
JOIN suppliers s ON p.supplier_id = s.supplier_id
ORDER BY p.product_id;

-- 2. View sales with customer names
SELECT
    sa.sale_id,
    c.customer_name,
    sa.sale_date,
    sa.total_amount
FROM sales sa
JOIN customers c ON sa.customer_id = c.customer_id
ORDER BY sa.sale_date;

-- 3. View individual sale details
SELECT
    sd.sale_detail_id,
    sd.sale_id,
    c.customer_name,
    p.product_name,
    sd.quantity,
    sd.unit_price,
    sd.subtotal
FROM sale_details sd
JOIN sales sa ON sd.sale_id = sa.sale_id
JOIN customers c ON sa.customer_id = c.customer_id
JOIN products p ON sd.product_id = p.product_id
ORDER BY sd.sale_id, sd.sale_detail_id;

-- 4. Customer sales summary
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(DISTINCT sa.sale_id) AS number_of_sales,
    COALESCE(SUM(sd.subtotal), 0) AS total_spent
FROM customers c
LEFT JOIN sales sa ON c.customer_id = sa.customer_id
LEFT JOIN sale_details sd ON sa.sale_id = sd.sale_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC;

-- 5. Best-selling products
SELECT
    p.product_id,
    p.product_name,
    SUM(sd.quantity) AS quantity_sold,
    SUM(sd.subtotal) AS sales_revenue
FROM products p
JOIN sale_details sd ON p.product_id = sd.product_id
GROUP BY p.product_id, p.product_name
ORDER BY quantity_sold DESC;

-- 6. Overall sales statistics
SELECT
    COUNT(*) AS number_of_sales,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS average_sale,
    MAX(total_amount) AS highest_sale,
    MIN(total_amount) AS lowest_sale
FROM sales;


-- =========================================================
-- CRUD EXAMPLES
-- Uncomment and adjust before executing.
-- =========================================================

-- INSERT: Add a new product
-- INSERT INTO products
-- (product_name, category_id, supplier_id, price, stock_quantity)
-- VALUES ('Example Product', 1, 1, 2.50, 20);

-- UPDATE: Change product information
-- UPDATE products
-- SET product_name = 'Updated Product', price = 3.00
-- WHERE product_id = 1;

-- DELETE: Remove an unreferenced product
-- DELETE FROM products
-- WHERE product_id = 1;
