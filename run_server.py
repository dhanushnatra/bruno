from Server import app
from os import system

if __name__ == "__main__":
    system("clear")
    system("uvicorn Server:app --host 0.0.0.0 --port 5000 --reload")