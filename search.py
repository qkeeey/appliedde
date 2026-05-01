from sentence_transformers import SentenceTransformer
import psycopg

DB_URL = "postgresql://postgres:postgres@localhost:5433/vectordb"

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

query = input("Enter your search query: ")

query_embedding = model.encode(query).tolist()

with psycopg.connect(DB_URL) as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT
                tool_name,
                category,
                description,
                1 - (embedding <=> %s::vector) AS similarity
            FROM tool_docs
            ORDER BY embedding <=> %s::vector
            LIMIT 3;
            """,
            (query_embedding, query_embedding),
        )

        results = cur.fetchall()

print("\nTop semantic matches:\n")

for rank, row in enumerate(results, start=1):
    tool_name, category, description, similarity = row
    print(f"{rank}. {tool_name}")
    print(f"   Category: {category}")
    print(f"   Similarity: {similarity:.4f}")
    print(f"   Description: {description}")
    print()
