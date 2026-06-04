import json
import threading
import time

from .llm import ask_llm
from .generator import create_structure


def generate(project_description):
    running = True

    def loading_animation():
        states = [
            "Generating",
            "Generating .",
            "Generating . .",
            "Generating . . ."
        ]

        i = 0

        while running:
            print(f"\r{states[i % 4]:<30}", end="", flush=True)
            i += 1
            time.sleep(0.3)

    loader = threading.Thread(target=loading_animation)
    loader.daemon = True
    loader.start()

    try:
        response = ask_llm(project_description)
        data = json.loads(response)

        create_structure(data)

        running = False
        loader.join()

        return data.get("project_name")

    except Exception:
        running = False
        loader.join()

        print("\rProject created.          ")

        return None
