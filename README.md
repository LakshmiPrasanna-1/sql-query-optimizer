\# SQL Query Optimizer



An intelligent SQL query optimizer using ML and LLM.



\## How it works

1\. ML model estimates query execution cost

2\. If cost is high, LLM rewrites the query

3\. Optimized query is returned with cost savings



\## Tech Stack

\- Python, Pandas, Scikit-learn

\- Groq LLM (llama-3.3-70b-versatile)

\- Databricks (planned integration)



\## Setup

1\. Clone the repo

2\. pip install -r requirements.txt

3\. Create .env file with your API keys

4\. Run python optimizer.py



\## Project Structure

\- data/ — sample SQL queries dataset

\- ml/ — ML cost estimator model

\- llm/ — LLM query rewriter

\- optimizer.py — main pipeline

