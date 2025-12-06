# setup_project.py
import os

folders = ["domain", "application", "infrastructure", "cache"]

files = {
    "requirements.txt": """streamlit>=1.30.0
pandas>=2.0.0
yahooquery>=2.3.0
mftool>=2.6
plotly>=5.18.0
pydantic>=2.0.0""",

    "config.py": """# FundScope Configuration
SEARCH_ON_ENTER = True
CACHE_EXPIRY_HOURS = 24
CACHE_FILE = "cache/data_store.json"
""",
    "app.py": "# Entry point for Streamlit UI\nimport streamlit as st\nst.title('FundScope')\n",
    "domain/__init__.py": "",
    "domain/models.py": "# Define your Asset, Holding, and PortfolioPosition classes here\n",
    "domain/interfaces.py": "# Define IDataRepository interface here\n",
    "application/__init__.py": "",
    "infrastructure/__init__.py": ""
}


def create_structure():
    # Create Sub-directories
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✅ Created folder: {folder}/")

    # Create Files
    for filename, content in files.items():
        if not os.path.exists(filename):
            with open(filename, "w") as f:
                f.write(content)
            print(f"✅ Created file:   {filename}")


if __name__ == "__main__":
    create_structure()

    import os

    # The Complete File List from PRD v3.0
    structure = {
        # Root
        "config.py": "# Global Settings\nSEARCH_ON_ENTER = True\nCACHE_EXPIRY_HOURS = 24\nCACHE_FILE = 'cache/data_store.json'",
        ".gitignore": "cache/\nvenv/\n__pycache__/\n.env\n",
        "requirements.txt": "streamlit>=1.30.0\npandas>=2.0.0\nyahooquery>=2.3.0\nmftool>=2.6\nplotly>=5.18.0\npydantic>=2.0.0",
        "app.py": "# LAYER 4: Streamlit UI\nimport streamlit as st\n",

        # Domain (Layer 1)
        "domain/__init__.py": "",
        "domain/models.py": "# LAYER 1: Domain Models (Populated in Phase 1)\n",
        "domain/interfaces.py": "# LAYER 1: Interfaces (Populated in Phase 1)\n",

        # Application (Layer 2)
        "application/__init__.py": "",
        "application/blender.py": "# LAYER 2: Math Logic (To be built in Phase 3)\n",
        "application/services.py": "# LAYER 2: Search & Recommendation Logic (To be built in Phase 3)\n",

        # Infrastructure (Layer 3)
        "infrastructure/__init__.py": "",
        "infrastructure/repository.py": "# LAYER 3: API Adapters (To be built in Phase 2)\n",
        "infrastructure/cache_manager.py": "# LAYER 3: JSON Cache Logic (To be built in Phase 2)\n",

        # Cache Folder
        "cache/data_store.json": "{}"
    }


    def validate_and_fix():
        print("🔍 Validating Project Structure against PRD v3.0...")

        # Ensure cache folder exists
        if not os.path.exists("cache"):
            os.makedirs("cache")

        for filepath, content in structure.items():
            # Create directories if needed
            directory = os.path.dirname(filepath)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
                print(f"   📂 Created Directory: {directory}/")

            # Create file if it doesn't exist
            if not os.path.exists(filepath):
                with open(filepath, "w") as f:
                    f.write(content)
                print(f"   ✅ Created Missing File: {filepath}")
            else:
                print(f"   🆗 Exists: {filepath}")

        print("\n🎉 Structure is 100% Complete.")


    if __name__ == "__main__":
        validate_and_fix()