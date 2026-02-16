import os
from pathlib import Path

from dotenv import load_dotenv

CONFIG_FILE = Path(__file__).parent.parent / "config.env"
ENV_LIST = ["API_KEY", "BASE_URL", "MODEL_NAME"]
TITLE_SCREEN = "### AutoCompete 1.0.0"

# Secrets
load_dotenv(CONFIG_FILE)
API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")

# AI info
AI = {
    "deepseek-reasoner": ""
}


def update_file() -> None:
    with open(CONFIG_FILE, "w") as conf:
        for key in ENV_LIST:
            print(f"{key}={os.getenv(key)}", file=conf)


def reload() -> None:
    global API_KEY, BASE_URL, MODEL_NAME
    API_KEY = os.getenv("API_KEY")
    BASE_URL = os.getenv("BASE_URL")
    MODEL_NAME = os.getenv("MODEL_NAME")
    update_file()
