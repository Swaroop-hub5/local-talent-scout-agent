import json
import os
import time
from sqlalchemy import create_engine, text, Column, String, Integer, Float, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker
from pgvector.sqlalchemy import Vector
from sentence_transformers import SentenceTransformer

# 1. Configuration
DB_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/talent_scout")
JSON_FILE = "data_simulation/synthetic_data.json"

# 2. Define the Table Schema
Base = declarative_base()

class Creator(Base):
    __tablename__ = "creators"
    
    id = Column(String, primary_key=True)
    name = Column(String)
    handle = Column(String)
    platform = Column(String)
    bio = Column(String)
    primary_category = Column(String)
    follower_count = Column(Integer)
    engagement_rate = Column(Float)
    
    # The Magic Column: Stores the semantic meaning of the bio
    # 384 is the dimension size of the 'all-MiniLM-L6-v2' model
    embedding = Column(Vector(384)) 

def seed_data():
    print("Connecting to Database...")
    engine = create_engine(DB_URL)
    Session = sessionmaker(bind=engine)
    session = Session()

    # 3. Enable pgvector extension & Reset Table
    try:
        session.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        session.commit()
        print("pgvector extension enabled.")
        
        Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)
        print("Table 'creators' recreated.")
    except Exception as e:
        print(f"Database Setup Error: {e}")
        return

    # 4. Load JSON Data
    print(f"Loading data from {JSON_FILE}...")
    with open(JSON_FILE, "r") as f:
        raw_data = json.load(f)
    
    print(f"   Found {len(raw_data)} records.")

    # 5. Load Embedding Model (Downloads automatically on first run)
    print("Loading AI Model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # 6. Generate Embeddings & Prepare Objects
    print("Generating vectors and inserting records (this may take 30-60s)...")
    start_time = time.time()
    
    # We process in batches if memory were an issue, but 10k is fine for bulk
    bios = [item['bio'] for item in raw_data]
    embeddings = model.encode(bios, show_progress_bar=True)
    
    creator_objects = []
    for i, item in enumerate(raw_data):
        creator = Creator(
            id=item['id'],
            name=item['name'],
            handle=item['handle'],
            platform=item['platform'],
            bio=item['bio'],
            primary_category=item['primary_category'],
            follower_count=item['follower_count'],
            engagement_rate=item['engagement_rate'],
            embedding=embeddings[i]  # The vector!
        )
        creator_objects.append(creator)

    # 7. Bulk Insert
    session.add_all(creator_objects)
    session.commit()
    session.close()
    
    duration = time.time() - start_time
    print(f"\nSUCCESS: Seeded {len(creator_objects)} creators in {duration:.2f} seconds.")

if __name__ == "__main__":
    seed_data()