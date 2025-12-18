import json
import random
from faker import Faker
from datetime import datetime

# Initialize Faker
fake = Faker()

# Define "Clusters" to make the data realistic for an ML Agent
# The agent will need to distinguish between these categories.
CLUSTERS = {
    "Tech & Coding": {
        "keywords": ["python", "ai", "setup", "desk tour", "coding", "software engineer", "keyboard", "monitor", "productivity"],
        "bio_templates": [
            "Building software at {company}. Sharing my desk setup and code tips.",
            "Senior dev explaining {tech} in 60 seconds.",
            "Reviewing the latest tech gadgets and developer tools.",
            "Python enthusiast | AI researcher | {hobby}"
        ]
    },
    "Fitness & Health": {
        "keywords": ["gym", "workout", "protein", "running", "yoga", "wellness", "gains", "nutrition", "marathon"],
        "bio_templates": [
            "Helping you run your first 5k. Certified trainer.",
            "Yoga teacher based in {city}. Mindfulness and movement.",
            "Gym rat sharing daily workouts and nutrition hacks.",
            "Professional athlete training for {event}."
        ]
    },
    "Sustainable Fashion": {
        "keywords": ["thrift", "vintage", "ootd", "sustainable", "upcycling", "fashion", "style", "streetwear"],
        "bio_templates": [
            "Thrifting my way through {city}. Sustainable style only.",
            "Upcycling old clothes into new trends. DIY fashion.",
            "Daily OOTD inspiration. Vintage lover.",
            "Stylist for the modern minimalist."
        ]
    },
    "Gaming": {
        "keywords": ["streamer", "fps", "rpg", "setup", "twitch", "console", "pc gaming", "esports"],
        "bio_templates": [
            "Live every evening playing {game}. Join the squad.",
            "Speedrunner and variety streamer. High energy.",
            "Reviewing indie games and hidden gems.",
            "Professional esports player for {team}."
        ]
    }
}

PLATFORMS = ["Instagram", "TikTok", "YouTube", "Twitch"]

def generate_creator():
    # 1. Pick a cluster (give them a specific 'vibe')
    cluster_name = random.choice(list(CLUSTERS.keys()))
    cluster_data = CLUSTERS[cluster_name]
    
    # 2. Generate basic profile
    profile = fake.profile()
    name = profile['name']
    
    # 3. Create a realistic handle
    handle = f"@{name.replace(' ', '').lower()}_{random.randint(1, 99)}"
    
    # 4. Generate Bio using cluster templates
    bio_template = random.choice(cluster_data['bio_templates'])
    bio = bio_template.format(
        company=fake.company(),
        tech=random.choice(["Rust", "Python", "React", "Go"]),
        hobby=fake.word(),
        city=fake.city(),
        event="the Olympics",
        game=random.choice(["Valorant", "Minecraft", "Cyberpunk", "Elden Ring"]),
        team=fake.word()
    )
    
    # 5. Add some random keywords from the cluster to the bio for better vector search matching
    tags = random.sample(cluster_data['keywords'], k=3)
    bio += f" #{tags[0]} #{tags[1]} #{tags[2]}"

    return {
        "id": fake.uuid4(),
        "name": name,
        "handle": handle,
        "platform": random.choice(PLATFORMS),
        "primary_category": cluster_name,
        "bio": bio,
        "follower_count": random.randint(10_000, 5_000_000),
        "engagement_rate": round(random.uniform(0.5, 8.5), 2),
        "is_verified": random.choice([True, False]),
        "location": fake.country(),
        "created_at": datetime.now().isoformat()
    }

def main():
    print("Generating synthetic influencer data...")
    creators = [generate_creator() for _ in range(10000)]
    
    output_path = "data_simulation/synthetic_data.json"
    with open(output_path, "w") as f:
        json.dump(creators, f, indent=2)
    
    print(f"Generated {len(creators)} profiles.")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    main()