CREATE EXTENSION IF NOT EXISTS vector;

DROP TABLE IF EXISTS tool_docs;

CREATE TABLE tool_docs (
    id SERIAL PRIMARY KEY,
    tool_name TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    embedding vector(384)
);
