from sentence_transformers import SentenceTransformer
import psycopg

DB_URL = "postgresql://postgres:postgres@localhost:5433/vectordb"

docs = [
    {
        "tool_name": "PostgreSQL",
        "category": "Database",
        "description": "PostgreSQL is a relational database used to store structured data with SQL, transactions, indexes, joins, and extensions."
    },
    {
        "tool_name": "pgvector",
        "category": "Vector Search",
        "description": "pgvector is a PostgreSQL extension for storing embeddings and performing vector similarity search for AI applications."
    },
    {
        "tool_name": "Apache Airflow",
        "category": "Workflow Orchestration",
        "description": "Apache Airflow schedules and monitors data pipelines using DAGs, tasks, dependencies, and workflow automation."
    },
    {
        "tool_name": "Apache NiFi",
        "category": "Data Ingestion",
        "description": "Apache NiFi automates movement of data between systems with visual data flows, processors, queues, and connectors."
    },
    {
        "tool_name": "Elasticsearch",
        "category": "Search Engine",
        "description": "Elasticsearch is a distributed search and analytics engine for full-text search, logs, and fast document retrieval."
    },
    {
        "tool_name": "Kibana",
        "category": "Visualization",
        "description": "Kibana is a visualization and dashboard tool used to explore Elasticsearch data, logs, metrics, and analytics."
    },
    {
        "tool_name": "Docker",
        "category": "Containerization",
        "description": "Docker packages applications and dependencies into containers so software can run consistently across environments."
    },
    {
        "tool_name": "pgAdmin",
        "category": "Database Management",
        "description": "pgAdmin is a graphical administration tool for managing PostgreSQL databases, writing SQL queries, and inspecting tables."
    }
]

print("Loading embedding model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

with psycopg.connect(DB_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("DELETE FROM tool_docs;")

        for doc in docs:
            embedding = model.encode(doc["description"]).tolist()

            cur.execute(
                """
                INSERT INTO tool_docs (tool_name, category, description, embedding)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    doc["tool_name"],
                    doc["category"],
                    doc["description"],
                    embedding,
                ),
            )

        cur.execute(
            """
            CREATE INDEX IF NOT EXISTS tool_docs_embedding_hnsw_idx
            ON tool_docs
            USING hnsw (embedding vector_cosine_ops);
            """
        )

    conn.commit()

print("Data loaded successfully.")

