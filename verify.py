import sys
import asyncio
import os

# 1. Test Imports (Library Versions)
print("🔍 Checking Python Libraries...")
try:
    import langgraph
    import mem0
    import fastapi
    import pydantic
    import psycopg2
    import duckdb
    import langfuse
    
   # print(f"   ✅ LangGraph: {langgraph.__version__}")
    print(f"   ✅ Mem0: {mem0.__version__}")
    print(f"   ✅ FastAPI: {fastapi.__version__}")
    print(f"   ✅ Pydantic: {pydantic.__version__}")
    print(f"   ✅ DuckDB: {duckdb.__version__}")
    print("   ✅ All libraries imported successfully.\n")
except ImportError as e:
    print(f"   ❌ MISSING LIBRARY: {e}")
    print("   👉 Run: pip install -r requirements.txt")
    sys.exit(1)

# 2. Test Database Connection
print("🔍 Testing Database Connection (Postgres)...")
from sqlalchemy import create_engine, text

# Matches the docker-compose.yml credentials
DB_URL = "postgresql://user:password@localhost:5432/talent_scout"

try:
    engine = create_engine(DB_URL)
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("   ✅ Successfully connected to Postgres!")
        
        # Test pgvector extension
        try:
            connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
            print("   ✅ 'vector' extension is enabled (pgvector is working).")
        except Exception as e:
            print(f"   ⚠️ Could not enable pgvector: {e}")
            
except Exception as e:
    print(f"   ❌ CONNECTION FAILED: {e}")
    print("   👉 Check if Docker is running: 'docker ps'")
    print("   👉 Check credentials in docker-compose.yml")

# 3. Test Local LLM (Ollama) Connection
import httpx

async def check_ollama():
    print("\n🔍 Testing Local LLM (Ollama)...")
    url = "http://localhost:11434/api/tags" # Standard Ollama endpoint
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(url)
            if resp.status_code == 200:
                models = [m['name'] for m in resp.json()['models']]
                print(f"   ✅ Ollama is RUNNING.")
                print(f"   found models: {models}")
                
                if "llama3:latest" not in models and "llama3" not in str(models):
                     print("   ⚠️ WARNING: 'llama3' model not found.")
                     print("   👉 Run: 'ollama pull llama3' in your terminal.")
            else:
                print(f"   ❌ Ollama responded with error: {resp.status_code}")
    except Exception as e:
        print(f"   ❌ Could not connect to Ollama: {e}")
        print("   👉 Ensure Ollama is running locally or in Docker.")

if __name__ == "__main__":
    asyncio.run(check_ollama())
    print("\n🚀 ENVIRONMENT CHECK COMPLETE.")