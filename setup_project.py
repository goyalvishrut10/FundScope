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