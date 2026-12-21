import sqlite3

# Creating a temporary database in computer memory
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Creating tables and filling them with data
cursor.executescript("""
CREATE TABLE users (user_id INT, name Text, city TEXT);
INSERT INTO users VALUES 
     (1, 'Semen', 'Moscow'),
     (2, 'Andrey', 'Grazy'), 
     (3, 'Elena', 'Omsk'),
     (4, 'Masha', 'Krasnodar')

CREATE TABLE orders (order_id INT, user_id INT, amount INT, status TEXT);
INSERT INTO orders VALUES 
    (101, 1, 500, 'completed'),
    (102, 1, 700, 'completed'),
    (103, 2, 300, 'completed'),
    (104, 2, 900, 'cancelled'),
    (105, 3, 1500, 'completed');

""") 


query = """
SELECT 
    u.name, 
    SUM(o.amount) AS total_spent
FROM users u
INNER JOIN orders o ON u.user_id = o.user_id
WHERE o.status = 'completed'
GROUP BY u.name
HAVING SUM(o.amount) > 1000;
"""

# We execute the query and display the result in the console
for row in cursor.execute(query):
    print(row)


conn.close()    