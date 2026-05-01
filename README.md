# pgvector Semantic Search Demo

This repository is prepared for the YZV 322E Applied Data Engineering individual tool presentation assignment.

## 1. What is this tool?

pgvector is an open-source PostgreSQL extension for storing and searching vector embeddings directly inside PostgreSQL. It allows PostgreSQL to perform vector similarity search, which is useful for semantic search, recommendation systems, retrieval-augmented generation, and other AI-related data applications.

In this demo, pgvector is used to build a semantic search system over data engineering tools such as PostgreSQL, Apache Airflow, Apache NiFi, Elasticsearch, Kibana, Docker, and pgAdmin.

## 2. Course connection

pgvector is directly connected to the course because it extends PostgreSQL, one of the seven core tools of the course. The demo also uses Docker for reproducible setup and pgAdmin can be used to inspect the database tables and run SQL queries.

Connection to course tools:

- PostgreSQL: pgvector is installed as a PostgreSQL extension.
- Docker: the database runs inside a Docker container.
- pgAdmin: can be used to inspect the database and execute SQL queries.
- Elasticsearch: pgvector can be compared with search engines and vector search tools.
- Apache Airflow / Apache NiFi: these tools could be used in a pipeline to generate, move, and store embeddings.
- Kibana: relevant as a visualization/search ecosystem comparison point.

## 3. Prerequisites

Tested environment:

- OS: Kubuntu 26.04 LTS, KDE Plasma 6.6, Wayland
- Docker installed
- Docker Compose installed
- Python 3.10 or newer
- Git installed
- Optional: pgAdmin for visual database inspection

Check versions:

    docker --version
    docker compose version
    python3 --version
    git --version

## 4. Installation

Clone the repository:

    git clone https://github.com/qkeeey/appliedde.git
    cd appliedde

Start the PostgreSQL + pgvector database:

    docker compose up -d

Check that the container is running:

    docker ps

Create and activate a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install Python dependencies:

    pip install -r requirements.txt

## 5. Running the example

First, load the demo data and generate embeddings:

    python load_data.py

Expected message:

    Loading embedding model...
    Data loaded successfully.

Then run semantic search:

    python search.py

Example search queries:

    tool for scheduling data pipelines

    database extension for AI search

    visualize search logs and dashboards

    move data between systems

    containerized reproducible environment

## 6. Expected output

Example:

    Enter your search query: tool for scheduling data pipelines

    Top semantic matches:

    1. Apache Airflow
       Category: Workflow Orchestration
       Similarity: 0.6812
       Description: Apache Airflow schedules and monitors data pipelines using DAGs, tasks, dependencies, and workflow automation.

    2. Apache NiFi
       Category: Data Ingestion
       Similarity: 0.4915
       Description: Apache NiFi automates movement of data between systems with visual data flows, processors, queues, and connectors.

    3. Docker
       Category: Containerization
       Similarity: 0.3510
       Description: Docker packages applications and dependencies into containers so software can run consistently across environments.

The exact similarity values may differ slightly depending on package and model versions.

## 7. Inspecting the database with pgAdmin

Create a new pgAdmin server connection:

    Name: pgvector-demo
    Host: localhost
    Port: 5433
    Maintenance database: vectordb
    Username: postgres
    Password: postgres

Then open:

    Servers
    → pgvector-demo
    → Databases
    → vectordb
    → Schemas
    → public
    → Tables
    → tool_docs

Useful SQL queries:

    SELECT id, tool_name, category, description
    FROM tool_docs;

Check the vector dimensions:

    SELECT tool_name, vector_dims(embedding) AS dimensions
    FROM tool_docs;

Check that pgvector is installed:

    SELECT extname, extversion
    FROM pg_extension
    WHERE extname = 'vector';

Check the pgvector index:

    SELECT indexname, indexdef
    FROM pg_indexes
    WHERE tablename = 'tool_docs';

## 8. How the demo works

The demo follows this pipeline:

    Tool descriptions
            ↓
    Sentence embedding model
            ↓
    384-dimensional vectors
            ↓
    PostgreSQL table with pgvector
            ↓
    User query converted to embedding
            ↓
    Cosine similarity search
            ↓
    Top matching tools

The table uses this pgvector column:

    embedding vector(384)

The semantic search query uses cosine distance:

    ORDER BY embedding <=> query_vector

A smaller cosine distance means the stored document is more semantically similar to the query.

## 9. Stopping the demo

Stop the Docker container:

    docker compose down

Stop and delete the database volume:

    docker compose down -v

Use docker compose down -v only if you want a clean reset.

## 10. AI usage disclosure

I used ChatGPT to help understand pgvector and design the repository structure. Also to plan the presentation flow. 
  
## 11. References

- pgvector GitHub repository: https://github.com/pgvector/pgvector
- pgvector Docker image: https://hub.docker.com/r/pgvector/pgvector
- PostgreSQL documentation: https://www.postgresql.org/docs/
- Sentence Transformers documentation: https://www.sbert.net/
