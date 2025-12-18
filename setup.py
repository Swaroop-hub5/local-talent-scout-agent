import os
from pathlib import Path

# Define the project name
project_name = "autonomous-talent-scout"

# Define the folder structure and files
structure = {
    project_name: [
        ".env.example",
        ".gitignore",
        "docker-compose.yml",
        "README.md",
        "requirements.txt",
        "setup.py",  # We can delete this later
        
        # Data Simulation
        "data_simulation/__init__.py",
        "data_simulation/synthetic_data.json",
        "data_simulation/generator.py",
        "data_simulation/seeder.py",
        
        # Source Code
        "src/__init__.py",
        "src/config.py",
        
        "src/agent/__init__.py",
        "src/agent/graph.py",
        "src/agent/nodes.py",
        "src/agent/state.py",
        "src/agent/tools.py",
        
        "src/memory/__init__.py",
        "src/memory/vector_db.py",
        "src/memory/user_memory.py",
        
        "src/models/__init__.py",
        "src/models/schemas.py",
        
        # API
        "api/__init__.py",
        "api/main.py",
        "api/dependencies.py",
        "api/routes/__init__.py",
        "api/routes/chat.py",
        "api/routes/health.py",
        
        # UI
        "ui/app.py",
        "ui/assets/.keep", # .keep ensures git tracks empty folders
        
        # Tests
        "tests/__init__.py",
        "tests/conftest.py",
        "tests/unit/test_tools.py",
        "tests/integration/test_agent_flow.py",
    ]
}

def create_structure():
    print(f"🚀 Building project: {project_name}...")
    
    for base_dir, paths in structure.items():
        for path in paths:
            full_path = Path(base_dir) / path
            
            # Create directories
            if "." not in full_path.name: # It's likely a directory if no extension
                full_path.mkdir(parents=True, exist_ok=True)
            else:
                # Ensure parent directory exists first
                full_path.parent.mkdir(parents=True, exist_ok=True)
                # Create empty file
                full_path.touch()
                print(f"Created: {full_path}")

    print("\n✅ Project structure created successfully!")
    print(f"👉 Type 'cd {project_name}' to enter your new project.")

if __name__ == "__main__":
    create_structure()