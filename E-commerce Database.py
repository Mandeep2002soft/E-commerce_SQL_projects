import sqlite3

# Create connection
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# _______Create Customers table________

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT
)
""")

# ________Create Products table__________

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price INTEGER
)
""")

#______ Create Orders table______________

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER
)
""")
# Customers data
customers_data = [
    (1, "Aman", "Delhi"),
    (2, "Sara", "Mumbai"),
    (3, "John", "Delhi"),
    (4, "Anjali", "Bangalore"),
    (5, "Mike", "Chennai")
]

cursor.executemany("INSERT OR REPLACE INTO customers VALUES (?, ?, ?)", customers_data)

# Products data
products_data = [
    (101, "Laptop", "Electronics", 55000),
    (102, "Phone", "Electronics", 30000),
    (103, "Shirt", "Clothing", 1200),
    (104, "Shoes", "Footwear", 2500),
    (105, "Watch", "Accessories", 4000),
    (106, "Tablet", "Electronics", 20000),
    (107, "Camera", "Electronics", 45000)
]

cursor.executemany("INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?)", products_data)

# Orders data
orders_data = [
    (1, 1, 101, 1),
    (2, 2, 102, 1),
    (3, 3, 103, 2),
    (4, 4, 104, 1),
    (5, 5, 105, 1),
    (6, 1, 106, 1),
    (7, 2, 107, 1),
    (8, 3, 104, 1),
    (9, 4, 103, 2),
    (10, 5, 102, 1)
]

cursor.executemany("INSERT OR REPLACE INTO orders VALUES (?, ?, ?, ?)", orders_data)

#cursor.execute("select * from customers")
#cursor.execute("select * from products")
#cursor.execute("select * from orders")

# 1.Show all orders with:customer name,product name,quantity
cursor.execute('''select c.customer_name,p.product_name,o.quantity from customers c join orders o  on c.customer_id=o.customer_id join products p on o.product_id=p.product_id''')

# 2.Find total revenue
cursor.execute("select sum(o.quantity * p.price ) as total_price from orders o join products p on o.product_id=p.product_id")

# 3.Find revenue by city
cursor.execute("select c.city,sum(o.quantity * p.price ) as total_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.city order by total_price desc")

# 4.Find top customer by total spending
cursor.execute("select c.customer_name,sum(o.quantity * p.price ) as total_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.customer_name order by total_price desc limit 1")

# 5.Find customers who spent above average
cursor.execute("select c.customer_name,sum(o.quantity * p.price ) as total_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.customer_name having sum(o.quantity * p.price ) > (select avg(total_spend) from(select o.customer_id,sum(o.quantity * p.price ) as total_spend from orders o join products p on o.product_id=p.product_id group by o.customer_id) t ) ")

# 6.Find the customer who placed the highest number of orders
cursor.execute('select c.customer_name,count(o.order_id) as total_orders from customers c join orders o on c.customer_id=o.customer_id group by c.customer_name order by total_orders desc limit 1')

# 7.Find products that were never ordered
cursor.execute("select p.product_name from products p left join orders o on  p.product_id=o.product_id where o.product_id is null ")

# 8.Find second highest spending customer
cursor.execute("select c.customer_name,sum(o.quantity * p.price ) as total_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.customer_name order by total_price desc limit 1 offset 1")
#OR
#cursor.execute("select customer_name,total_price from (select c.customer_name,sum(o.quantity * p.price ) as total_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.customer_name) f group by customer_name order by total_price desc limit 1 offset 1")

# 9.Find city with highest average order value
cursor.execute("select c.city, avg(o.quantity * p.price ) as avg_price from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.city order by avg_price desc limit 1")

# 10.Find each customer’s contribution % to total revenue
#First_customer_name
#second_customer_spending
#Third_percentage(total_spending*100/total)
cursor.execute("select c.customer_name,sum(o.quantity*p.price) as total_spending,sum(o.quantity*p.price) * 100/(select sum(o.quantity*p.price)from orders o join products p on o.product_id=p.product_id )as customer_contribution from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=p.product_id group by c.customer_name order by customer_contribution desc ")

rows=cursor.fetchall()
columns=[i[0] for i in cursor.description]
for row in rows:
    record = dict(zip(columns, row))
    print(record)


conn.commit()