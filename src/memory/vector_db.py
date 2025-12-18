import os
from sqlalchemy import create_engine, text
from sentence_transformers import SentenceTransformer
from src.models.schemas import Creator, SearchResult

# Database Connection
DB_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/talent_scout")
engine = create_engine(DB_URL)

# Load the generic embedding model (same one used in seeding)
# NOTE: In a real prod env, you'd load this once in main.py to save RAM.
model = SentenceTransformer('all-MiniLM-L6-v2')

def search_creators(query: str, limit: int = 5) -> list[SearchResult]:
    """
    Semantic Search: Converts query -> Vector -> Postgres Cosine Similarity
    """
    # 1. Convert text query to vector
    query_vector = model.encode(query).tolist()
    
    # 2. SQL Query using pgvector's <=> operator (cosine distance)
    # We explicitly cast the list to a vector string for Postgres
    sql = text("""
        SELECT id, name, handle, platform, bio, primary_category, follower_count, engagement_rate,
               1 - (embedding <=> :vector) as similarity
        FROM creators
        ORDER BY similarity DESC
        LIMIT :limit;
    """)
    
    results = []
    with engine.connect() as conn:
        rows = conn.execute(sql, {"vector": str(query_vector), "limit": limit})
        
        for row in rows:
            # Map SQL row to Pydantic Model
            c = Creator(
                id=row.id, name=row.name, handle=row.handle, platform=row.platform,
                bio=row.bio, primary_category=row.primary_category,
                follower_count=row.follower_count, engagement_rate=row.engagement_rate
            )
            results.append(SearchResult(creator=c, score=row.similarity))
            
    return results