
from database.connection import get_connection
from database.queries import (
    view_products,
    view_customers,
    view_sales,
    view_sale_details,
    customer_sales_summary,
    best_selling_products,
    sales_summary,
    add_product,
    update_product,
    delete_product
)


def display_data(title, data):
    """Display database records in a readable format."""
    print(f"\n========== {title} ==========")

    if not data:
        print("No records found.")
        return

    for row in data:
        for key, value in row.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        print("-" * 35)


def main():
    """Run the Retail Store Management System."""
    print("\n===================================")
    print("   RETAIL STORE MANAGEMENT SYSTEM")
    print("===================================")

    connection = get_connection()

    if not connection:
        print("Unable to connect to the database.")
        return

    try:
        # Display the menu only once
        print("\n========== MAIN MENU ==========")
        print("1. View all products")
        print("2. View all customers")
        print("3. View all sales")
        print("4. View sale details")
        print("5. Customer sales summary")
        print("6. Best-selling products")
        print("7. Overall sales summary")
        print("8. Exit")
        print("9. Add a new product")
        print("10. Update a product")
        print("11. Delete a product")

        while True:
            choice = input(
                "\nEnter your choice (1-11): "
            ).strip()

            if choice == "1":
                display_data(
                    "ALL PRODUCTS",
                    view_products(connection)
                )

            elif choice == "2":
                display_data(
                    "ALL CUSTOMERS",
                    view_customers(connection)
                )

            elif choice == "3":
                display_data(
                    "ALL SALES",
                    view_sales(connection)
                )

            elif choice == "4":
                display_data(
                    "SALE DETAILS",
                    view_sale_details(connection)
                )

            elif choice == "5":
                display_data(
                    "CUSTOMER SALES SUMMARY",
                    customer_sales_summary(connection)
                )

            elif choice == "6":
                display_data(
                    "BEST-SELLING PRODUCTS",
                    best_selling_products(connection)
                )

            elif choice == "7":
                result = sales_summary(connection)
                display_data(
                    "OVERALL SALES SUMMARY",
                    [result]
                )

            elif choice == "8":
                print("\nThank you for using the system!")
                break

            elif choice == "9":
                print("\n========== ADD NEW PRODUCT ==========")

                try:
                    product_name = input(
                        "Enter product name: "
                    ).strip()

                    category_id = int(
                        input("Enter category ID: ")
                    )

                    supplier_id = int(
                        input("Enter supplier ID: ")
                    )

                    price = float(
                        input("Enter product price: ")
                    )

                    if not product_name:
                        print("Product name cannot be empty.")

                    elif category_id <= 0 or supplier_id <= 0:
                        print("Category and supplier IDs must be positive.")

                    elif price <= 0:
                        print("Price must be greater than zero.")

                    else:
                        add_product(
                            connection,
                            product_name,
                            category_id,
                            supplier_id,
                            price
                        )

                except ValueError:
                    print("Invalid input. Please enter valid numbers.")

            elif choice == "10":
                print("\n========== UPDATE PRODUCT ==========")

                try:
                    product_id = int(
                        input("Enter product ID: ")
                    )

                    product_name = input(
                        "Enter new product name: "
                    ).strip()

                    price = float(
                        input("Enter new price: ")
                    )

                    if product_id <= 0 or not product_name:
                        print("Please enter valid product details.")

                    elif price <= 0:
                        print("Price must be greater than zero.")

                    else:
                        update_product(
                            connection,
                            product_id,
                            product_name,
                            price
                        )

                except ValueError:
                    print("Invalid input. Please enter valid numbers.")

            elif choice == "11":
                print("\n========== DELETE PRODUCT ==========")

                try:
                    product_id = int(
                        input("Enter product ID to delete: ")
                    )

                    if product_id <= 0:
                        print("Product ID must be positive.")

                    else:
                        confirm = input(
                            "Are you sure you want to delete "
                            "this product? (yes/no): "
                        ).strip().lower()

                        if confirm == "yes":
                            delete_product(
                                connection,
                                product_id
                            )
                        else:
                            print("Product deletion cancelled.")

                except ValueError:
                    print("Invalid input. Please enter a valid product ID.")

            else:
                print(
                    "Invalid choice. Please enter a number from 1 to 11."
                )

    except Exception as error:
        print(f"An error occurred: {error}")

    finally:
        connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()
