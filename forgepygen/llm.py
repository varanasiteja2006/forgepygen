import requests


def ask_llm(user_prompt):
    prompt = f"""
Generate a complete project structure.

Rules:
1. Include useful starter code in Python files.
2. Include comments and TODOs where appropriate.
3. Always include README.md.
4. Always include .gitignore.
5. Always include requirements.txt.
6. README.md should contain setup instructions.
7. Return ONLY valid JSON.

Example:

{{
    "project_name": "Library Management System",
    "folders": ["books", "users"],
    "files": {{
        "README.md": "# Library Management System",
        ".gitignore": "__pycache__/\\n*.pyc\\n.venv/",
        "requirements.txt": "",
        "main.py": "def main():\\n    print('Hello World')\\n\\nif __name__ == '__main__':\\n    main()"
    }}
}}

Project Description:
{user_prompt}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        }
    )

    return response.json()["response"]
