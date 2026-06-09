import pickle
import pandas as pd
from dotenv import load_dotenv
from llm.query_rewriter import rewrite_query

load_dotenv()

# Load the trained ML model
with open("ml/model.pkl", "rb") as f:
    model = pickle.load(f)

def extract_features(sql: str):
    sql_lower = sql.lower()
    return pd.DataFrame([{
        "joins":        sql_lower.count("join"),
        "filters":      sql_lower.count("where") + sql_lower.count("having"),
        "selects_all":  1 if "select *" in sql_lower else 0,
        "has_groupby":  1 if "group by" in sql_lower else 0,
    }])

def optimize(sql: str):
    print("\n" + "="*55)
    print(f"Original query:\n{sql}")

    # Step 1 — ML estimates cost
    features = extract_features(sql)
    estimated_cost = model.predict(features)[0]
    print(f"\nEstimated cost: {estimated_cost:.0f} ms")

    # Step 2 — Only rewrite if expensive
    if estimated_cost > 300:
        print("Status: Expensive query — sending to LLM for rewriting...")
        optimized = rewrite_query(sql)
        new_features = extract_features(optimized)
        new_cost = model.predict(new_features)[0]
        print(f"\nOptimized query:\n{optimized}")
        print(f"\nNew estimated cost: {new_cost:.0f} ms")
        saved = estimated_cost - new_cost
        print(f"Saved: {saved:.0f} ms improvement!")
    else:
        print("Status: Query is already efficient — no rewrite needed.")
        optimized = sql

    return optimized

# Test the full pipeline
if __name__ == "__main__":
    queries = [
        "SELECT * FROM orders",
        "SELECT id FROM users WHERE age > 30",
        "SELECT * FROM orders o JOIN users u ON o.user_id = u.id WHERE status = 'pending'",
        "SELECT * FROM orders o JOIN users u ON o.user_id = u.id JOIN products p ON o.product_id = p.id",
    ]

    print("SQL QUERY OPTIMIZER — Full Pipeline Test")
    print("ML Cost Estimator + LLM Query Rewriter")

    for query in queries:
        optimize(query)

    print("\n" + "="*55)
    print("Pipeline test complete!")