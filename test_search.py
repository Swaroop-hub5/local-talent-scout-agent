from src.memory.vector_db import search_creators

print("🔎 Searching for: 'sustainable fashion in Berlin'")
results = search_creators("sustainable fashion in Berlin", limit=3)

for r in results:
    print(f"   ★ {r.score:.4f} | {r.creator.name} ({r.creator.handle})")
    print(f"     {r.creator.bio[:60]}...")