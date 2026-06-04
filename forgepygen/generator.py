from pathlib import Path


def create_structure(data):
    project_name = data.get("project_name")

    if not project_name:
        raise ValueError("Project name is missing")

    root = Path(project_name)
    root.mkdir(exist_ok=True)

    for folder in data.get("folders", []):
        (root / folder).mkdir(parents=True, exist_ok=True)

    for filename, content in data.get("files", {}).items():
        file_path = root / filename

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
    print("\n")
    print(f"Project created successfully!")
