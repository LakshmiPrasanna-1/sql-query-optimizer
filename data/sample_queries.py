import pandas as pd

queries = [
    {"query": "SELECT * FROM orders", 
     "joins": 0, "filters": 0, "execution_ms": 800},
    
    {"query": "SELECT id FROM users WHERE age > 30", 
     "joins": 0, "filters": 1, "execution_ms": 120},
    
    {"query": "SELECT o.id, u.name FROM orders o JOIN users u ON o.user_id = u.id", 
     "joins": 1, "filters": 0, "execution_ms": 450},
    
    {"query": "SELECT * FROM orders WHERE status='pending' AND date > '2024-01-01'", 
     "joins": 0, "filters": 2, "execution_ms": 300},
    
    {"query": "SELECT * FROM orders o JOIN users u ON o.user_id = u.id WHERE status='pending'", 
     "joins": 1, "filters": 1, "execution_ms": 600},
    
    {"query": "SELECT * FROM orders o JOIN users u ON o.user_id=u.id JOIN products p ON o.product_id=p.id", 
     "joins": 2, "filters": 0, "execution_ms": 950},
    
    {"query": "SELECT COUNT(*) FROM orders WHERE status='pending'", 
     "joins": 0, "filters": 1, "execution_ms": 90},
    
    {"query": "SELECT u.name, COUNT(o.id) FROM users u JOIN orders o ON u.id=o.user_id GROUP BY u.name", 
     "joins": 1, "filters": 0, "execution_ms": 520},
]

df = pd.DataFrame(queries)
df.to_csv("data/queries.csv", index=False)
print("Data saved successfully!")
print(df)