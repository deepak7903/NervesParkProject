import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Embeddings & LLM
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Neo4j credentials
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")
