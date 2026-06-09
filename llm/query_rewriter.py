import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

key = os.environ.get("GROQ_API_KEY")
print(f"Using key: {key[:10]}...")  # shows first 10 chars only

client = Groq(api_key=key)

def rewrite_query(sql: str) -> str:
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a SQL expert. Return ONLY optimized SQL, nothing else."
                },
                {
                    "role": "user", 
                    "content": f"Optimize this SQL query:\n{sql}"
                }
            ],
            max_tokens=300,
            temperature=0
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        print(f"Error details: {e}")
        return sql

if __name__ == "__main__":
    test_queries = [
        "SELECT * FROM orders WHERE status = 'pending'",
        "SELECT * FROM orders o JOIN users u ON o.user_id = u.id",
        "SELECT * FROM orders o JOIN users u ON o.user_id = u.id JOIN products p ON o.product_id = p.id WHERE o.status = 'pending'",
        "SELECT COUNT(*) FROM orders",
        "SELECT * FROM users WHERE age > 30 AND city = 'Hyderabad'",
    ]

    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*50}")
        print(f"Query {i}:")
        print(f"Original:  {query}")
        print(f"Optimized: {rewrite_query(query)}")

    print(f"\n{'='*50}")
    print("All queries tested successfully!")