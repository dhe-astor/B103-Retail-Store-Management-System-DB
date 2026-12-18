
def view_products(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT product_id, product_name, category_id,
               supplier_id, price
        FROM products
        ORDER BY product_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def view_customers(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT customer_id, customer_name
        FROM customers
        ORDER BY customer_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def view_sales(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.sale_id, c.customer_name,
               s.sale_date, s.total_amount
        FROM sales s
        JOIN customers c
        ON s.customer_id = c.customer_id
        ORDER BY s.sale_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def view_sale_details(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.sale_id, c.customer_name,
               p.product_name, sd.quantity,
               sd.unit_price, sd.subtotal
        FROM sale_details sd
        JOIN sales s ON sd.sale_id = s.sale_id
        JOIN customers c ON s.customer_id = c.customer_id
        JOIN products p ON sd.product_id = p.product_id
        ORDER BY s.sale_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def customer_sales_summary(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT c.customer_id, c.customer_name,
               COUNT(DISTINCT s.sale_id) AS total_sales,
               SUM(sd.subtotal) AS total_spent
        FROM customers c
        JOIN sales s ON c.customer_id = s.customer_id
        JOIN sale_details sd ON s.sale_id = sd.sale_id
        GROUP BY c.customer_id, c.customer_name
        ORDER BY c.customer_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def best_selling_products(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.product_id, p.product_name,
               SUM(sd.quantity) AS total_quantity_sold,
               SUM(sd.subtotal) AS total_revenue
        FROM products p
        JOIN sale_details sd ON p.product_id = sd.product_id
        GROUP BY p.product_id, p.product_name
        ORDER BY total_quantity_sold DESC
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def sales_summary(connection):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT COUNT(*) AS total_transactions,
               SUM(total_amount) AS total_revenue,
               AVG(total_amount) AS average_sale_value,
               MAX(total_amount) AS highest_sale,
               MIN(total_amount) AS lowest_sale
        FROM sales
    """)

    result = cursor.fetchone()
    cursor.close()
    return result

def add_product(connection, product_name, category_id, supplier_id, price):
    """Add a new product to the database."""
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO products
                (product_name, category_id, supplier_id, price)
            VALUES (%s, %s, %s, %s)
        """, (product_name, category_id, supplier_id, price))

        connection.commit()
        print("Product added successfully!")

    except Exception as error:
        connection.rollback()
        print(f"Error adding product: {error}")

    finally:
        cursor.close()


def update_product(connection, product_id, product_name, price):
    """Update an existing product's name and price."""
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE products
            SET product_name = %s, price = %s
            WHERE product_id = %s
        """, (product_name, price, product_id))

        connection.commit()

        if cursor.rowcount > 0:
            print("Product updated successfully!")
        else:
            print("Product ID not found.")

    except Exception as error:
        connection.rollback()
        print(f"Error updating product: {error}")

    finally:
        cursor.close()


def delete_product(connection, product_id):
    """Delete a product from the database."""
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM products
            WHERE product_id = %s
        """, (product_id,))

        connection.commit()

        if cursor.rowcount > 0:
            print("Product deleted successfully!")
        else:
            print("Product ID not found.")

    except Exception as error:
        connection.rollback()
        print(f"Error deleting product: {error}")

    finally:
        cursor.close()
