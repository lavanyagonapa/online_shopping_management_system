import mysql.connector

class database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            user="root",
            password="Lavanya",
            database="shopping",
            host="localhost"
        )
        self.csr = self.conn.cursor()

    def close(self):
        self.csr.close()
        self.conn.close()
        
    def commit(self):
        self.conn.commit()
        
    def rollback(self):
        self.conn.rollback()

db = database()
conn = db.conn
csr = db.csr

# query1 = """
#             CREATE TABLE customers(
#                 customer_id INT PRIMARY KEY AUTO_INCREMENT,
#                 name VARCHAR(100) NOT NULL,
#                 phone VARCHAR(15) NOT NULL,
#                 email VARCHAR(100) UNIQUE,
#                 address VARCHAR(255)
#             )
#         """
# csr.execute(query1)
# query2 = """
#             CREATE TABLE IF NOT EXISTS products(
#                 product_id INT PRIMARY KEY AUTO_INCREMENT,
#                 name VARCHAR(100) NOT NULL,
#                 price DECIMAL(10,2) NOT NULL,
#                 stock INT NOT NULL
#             )
#         """
# csr.execute(query2)
# query3 = """
#             CREATE TABLE IF NOT EXISTS orders(
#                 order_id INT PRIMARY KEY AUTO_INCREMENT,
#                 customer_id INT NOT NULL,
#                 order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
#                 total_amount DECIMAL(10,2) NOT NULL,
#                 status VARCHAR(30) DEFAULT 'Placed',
#                 FOREIGN KEY(customer_id)
#                 REFERENCES customers(customer_id)
#             )
#         """
# csr.execute(query3)
# query4 = """
#             CREATE TABLE IF NOT EXISTS order_items(
#                 item_id INT PRIMARY KEY AUTO_INCREMENT,
#                 order_id INT NOT NULL,
#                 product_id INT NOT NULL,
#                 quantity INT NOT NULL,
#                 price DECIMAL(10,2) NOT NULL,
#                 FOREIGN KEY(order_id)
#                 REFERENCES orders(order_id),
#                 FOREIGN KEY(product_id)
#                 REFERENCES products(product_id)
#             )
#         """
# csr.execute(query4)
# query5 = """
#             CREATE TABLE IF NOT EXISTS payments(
#                 payment_id INT PRIMARY KEY AUTO_INCREMENT,
#                 order_id INT NOT NULL,
#                 amount DECIMAL(10,2) NOT NULL,
#                 payment_mode VARCHAR(30),
#                 status VARCHAR(30) DEFAULT 'Pending',
#                 FOREIGN KEY(order_id)
#                 REFERENCES orders(order_id)
#             )
#         """
# csr.execute(query5)
# conn.commit()

class shopping:
    def __init__(self):
        self.db = database()
        self.conn = self.db.conn
        self.csr = self.db.csr

    def register_customer(self):
        try:
            name = input("Enter name of customer:")
            phone = input("Enter phone number of customer:")
            email = input("Enter email id of customer:") 
            address = input("Enter address of customer:")

            query = """insert into customers(name,phone,email,address) 
            values(%s,%s,%s,%s)"""  

            self.csr.execute(query,(name,phone,email,address))

            row = self.csr.lastrowid
            print(row)

            self.conn.commit()
            print("Registration success")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

    def update_customer(self):
        try:
            customer_id = int(input("Enter customer id to update:"))

            query = """select * from customers where customer_id = %s"""
            self.csr.execute(query,(customer_id,))
            row = self.csr.fetchone()

            if row==None:
                print("Customer Not Found")
                return
            
            print("\n1.Update Name")
            print("2.Update Number")
            print("3.Update Mail")
            print("4.Update Address")

            choice = int(input("Enter choice:"))

            match choice:
                case 1:
                    name = input("Enter new name:")
                    query = """update customers set name = %s where customer_id = %s"""
                    self.csr.execute(query,(name,customer_id))            
                case 2:
                    phone = input("Enter new phone number:")
                    query = """update customers set phone = %s where customer_id = %s"""
                    self.csr.execute(query,(phone,customer_id))
                case 3:
                    email = input("Enter new email id:")
                    query = """update customers set email = %s where customer_id = %s"""
                    self.csr.execute(query,(email,customer_id))
                case 4:
                    address = input("Enter new address:")
                    query = """update customers set address = %s where customer_id = %s"""
                    self.csr.execute(query,(address,customer_id))

                case _:
                    print("Invalid Choice")
                    return          

            self.conn.commit()
            print("Customer Updated Successfully")

        except ValueError as e:
            print(e)            
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def add_product(self):
        try:
            name = input("Enter product name:")
            price = float(input("Enter product price:"))
            stock = int(input("Enter product stock:"))

            query = """insert into products(name,price,stock) 
            values(%s,%s,%s)"""  

            self.csr.execute(query,(name,price,stock))
            self.conn.commit()
            print("Product Added Successfully")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

    def update_product(self):
        try:
            product_id = int(input("Enter product id to update:"))

            query = """select * from products where product_id = %s"""
            self.csr.execute(query,(product_id,))
            row = self.csr.fetchone()

            if row==None:
                print("Product Not Found")
                return
            
            print("\n1.Update Name")
            print("2.Update Price")
            print("3.Update Stock")

            choice = int(input("Enter choice:"))

            match choice:
                case 1:
                    name = input("Enter new name:")
                    query = """update products set name = %s where product_id = %s"""
                    self.csr.execute(query,(name,product_id))            
                case 2:
                    price = float(input("Enter new price:"))
                    query = """update products set price = %s where product_id = %s"""
                    self.csr.execute(query,(price,product_id))
                case 3:
                    stock = int(input("Enter new stock:"))
                    query = """update products set stock = %s where product_id = %s"""
                    self.csr.execute(query,(stock,product_id))

                case _:
                    print("Invalid Choice")
                    return          

            self.conn.commit()
            print("Product Updated Successfully")

        except ValueError as e:
            print(e)            
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def view_products(self):
        try:
            query = """select * from products"""
            self.csr.execute(query)
            data = self.csr.fetchall()
            if not data:
                print("No products are available.")
                return
            for i in data:
                print("Product ID:", i[0])
                print("Name:", i[1])
                print("Price:", i[2])
                print("Stock:", i[3])
                print(i[0],"Product Details fetched successfully.")
            print("All products fetched successfully.")
        except mysql.connector.Error as e:
            print(e)

    def search_product(self):
        try:
            product_id = int(input("Enter product id to search:"))

            query = """select * from products where product_id = %s"""
            self.csr.execute(query,(product_id,))
            row = self.csr.fetchone()

            if row==None:
                print("Product Not Found")
                return
            
            print("Product ID:", row[0])
            print("Name:", row[1])
            print("Price:", row[2])
            print("Stock:", row[3])
            print("Product details for product id:",product_id)

        except ValueError as e:
            print(e)            
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def place_order(self):
        try:
            customer_id = int(input("Enter customer id:"))

            query = "select * from customers where customer_id = %s"
            self.csr.execute(query,(customer_id,))
            row = self.csr.fetchone()

            if row == None:
                print("Customer Not Found")
                return

            product_id = int(input("Enter product id:"))

            query = "select * from products where product_id = %s"
            self.csr.execute(query,(product_id,))
            data = self.csr.fetchone()

            if data == None:
                print("Product not found")
                return
            
            price = data[2]
            stock = data[3]

            if stock <= 0:
                print("Product is out of stock")
                return
            
            quantity = int(input("Enter quantity:"))
            if quantity<=0:
                print("Quantity should be greater than 0")
                return 
            if quantity>stock:
                print("Insufficient stock")
                return

            amount = price*quantity
            query = """insert into orders(customer_id,order_date,total_amount,status)
            values(%s,NOW(),%s,%s)"""
            self.csr.execute(query,(customer_id,amount,"Order Placed"))

            order_id = self.csr.lastrowid
            query = """insert into order_items(order_id,product_id,quantity,price)
            values(%s,%s,%s,%s)"""
            self.csr.execute(query,(order_id,product_id,quantity,price))

            query = """update products set stock = stock-%s where
            product_id = %s"""
            self.csr.execute(query,(quantity,product_id))

            self.conn.commit()
            print("Order placed successfully")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def view_customer_orders(self):
        try:
            customer_id = int(input("Enter customer id:"))

            query = """select * from customers where customer_id = %s"""
            self.csr.execute(query,(customer_id,))
            row = self.csr.fetchone()

            if row == None:
                print("Customer not found")
                return

            query = """select * from orders where customer_id = %s"""
            self.csr.execute(query,(customer_id,))
            data = self.csr.fetchall()

            if not data:
                print("No orders found for this customers")

            for i in data:
                print("\norder id:",i[0])
                print("customer_id:",i[1])
                print("Order date:",i[2])
                print("Total amount:",i[3])
                print("Status:",i[4])

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

    def cancel_order(self):
        try:
            order_id = int(input("Enter order id to cancel:"))
            query = "select * from orders where order_id = %s"
            self.csr.execute(query,(order_id,))
            row = self.csr.fetchone()

            if row == None:
                print("Order not found") 
                return
            if row[4] == "Cancelled":
                print("Order already cancelled")
                return

            query = """select product_id,quantity from order_items
                        where order_id = %s"""
            self.csr.execute(query,(order_id,))
            data = self.csr.fetchall()

            for i in data:
                query = """update products set stock = stock + %s
                        where product_id = %s"""
                self.csr.execute(query, (i[1], i[0]))

            query = """update orders set status = %s where order_id = %s"""
            self.csr.execute(query,("Cancelled",order_id))

            self.conn.commit()

            print("Order Cancelled Successfully")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def process_payment(self):
        try:
            order_id = int(input("Enter order id for payment:"))
            query = "select * from orders where order_id = %s"
            self.csr.execute(query,(order_id,))
            row = self.csr.fetchone()

            if row == None:
                print("Order not found") 
                return
            if row[4] == "Cancelled":
                print("Order is cancelled. Payment cannot be processed.")
                return

            query = "select * from payments where order_id = %s"
            self.csr.execute(query,(order_id,))
            payment_row = self.csr.fetchone()

            if payment_row:
                print("Payment for this order already processed.")
                return

            amount = row[3]

            print("\n1.UPI")
            print("2.Credit Card")
            print("3.Debit Card")

            choice = int(input("Enter your choice:"))
            if choice == 1:
                payment_mode = "UPI"
            elif choice == 2:
                payment_mode = "Credit Card"
            elif choice == 3:
                payment_mode = "Debit Card"
            else:
                print("Invalid choice")
                return

            query = """insert into payments(order_id,amount,payment_mode,status)
                        values(%s,%s,%s,%s)"""
            self.csr.execute(query,(order_id,amount,payment_mode,"Completed"))

            query = """update orders set status = %s where order_id = %s"""
            self.csr.execute(query,("Paid",order_id))

            self.conn.commit()
            print("Payment processed successfully")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def view_order_history(self):
        try:
            customer_id = int(input("Enter customer id to view order history:"))
            
            query = """select * from customers where customer_id = %s"""
            self.csr.execute(query,(customer_id,))
            
            row = self.csr.fetchone()

            if row == None:
                print("Customer not found")
                return
            
            query = """select o.order_id, o.customer_id, o.order_date, o.total_amount, o.status,
                        p.product_id, p.name, p.price, oi.quantity
                        from orders o
                        join order_items oi on o.order_id = oi.order_id
                        join products p on oi.product_id = p.product_id 
                        where o.customer_id = %s
                        order by o.order_date desc"""
            self.csr.execute(query,(customer_id,))
            data = self.csr.fetchall()

            if not data:
                print("No orders found.")
                return

            for i in data:
                print("\nOrder ID:", i[0])
                print("Customer ID:", i[1])
                print("Order Date:", i[2])
                print("Total Amount:", i[3])
                print("Status:", i[4])
                print("Product ID:", i[5])
                print("Product Name:", i[6])
                print("Product Price:", i[7])
                print("Quantity:", i[8])

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

    def view_available_stock(self):
        try:
            query = """select product_id,name,stock from products"""
            self.csr.execute(query)
            data = self.csr.fetchall()

            if not data:
                print("No products available in stock.")
                return

            for i in data:
                print("\nProduct ID:", i[0])
                print("Name:", i[1])
                print("Stock:", i[2])

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

s = shopping()
# s.register_customer()
# s.update_customer()
# s.add_product()
# s.update_product()
# s.view_products()
# s.search_product()
# s.place_order()
# s.view_customer_orders()
# s.cancel_order()
# s.process_payment()
# s.view_order_history()
# s.view_available_stock()
