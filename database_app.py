import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    age INTEGER
)
""")

print("Table created successfully!")

# Insert user (Parameterized Query)
def insert_user(name, email, age):
    cursor.execute("INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
                   (name, email, age))
    conn.commit()
    print("User inserted successfully!")

# Fetch all users
def fetch_users():
    cursor.execute("SELECT * FROM users")
    records = cursor.fetchall()
    print("\nUsers List:")
    for row in records:
        print(row)

# Update user
def update_user(user_id, new_age):
    cursor.execute("UPDATE users SET age = ? WHERE id = ?",
                   (new_age, user_id))
    conn.commit()
    print("User updated successfully!")

# Delete user
def delete_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?",
                   (user_id,))
    conn.commit()
    print("User deleted successfully!")

# Example usage
insert_user("Dhruv", "dhruv@email.com", 21)
insert_user("Rahul", "rahul@email.com", 23)

fetch_users()

update_user(1, 25)
fetch_users()

delete_user(2)
fetch_users()

# Close connection
conn.close()
