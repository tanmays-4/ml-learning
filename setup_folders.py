from pathlib import Path

folders = [
    "data", "notes/tutor-sessions", "cheatsheets", "paper-notes", "extras", "utils",
    "phase00-prerequisites/tools", "phase00-prerequisites/math",
    "phase01-data-science", "phase02-core-ml", "phase03-serious-ml",
    "phase04-deep-learning", "phase05-computer-vision", "phase06-nlp",
    "phase07-generative-ai", "phase08-rag", "phase09-agentic-ai",
    "phase10-mcp", "phase11-mlops", "phase12-advanced",
    "capstones", "career",
]

for name in folders:
    p = Path(name)
    p.mkdir(parents=True, exist_ok=True)
    (p / ".gitkeep").touch()  # lets Git track empty folders

gitignore = """.venv/
data/
__pycache__/
.ipynb_checkpoints/
*.pt
*.pth
*.h5
*.ckpt
.env
.DS_Store
"""
if not Path(".gitignore").exists():
    Path(".gitignore").write_text(gitignore)

Path("checkins.txt").touch()
print("Created", len(folders), "folders + .gitignore + checkins.txt")
