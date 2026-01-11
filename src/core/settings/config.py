import os
import dotenv

dotenv.load_dotenv()

PASSWORD = os.getenv("POSTGRES_PASSWORD")
USER = os.getenv("POSTGRES_USER")
DB = os.getenv("POSTGRES_DB")
HOST = os.getenv("POSTGRES_HOST", "localhost")
PORT = os.getenv("POSTGRES_PORT","5432")

APPLICATION_ID = os.getenv("APPLICATION_ID")
PUPLIC_KEY = os.getenv("PUBLIC_KEY")
CLIENT_ID = os.getenv("CLIENT_ID")
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

MANAGER_1 = int(os.getenv("manager1"))
MANAGER_2 = int(os.getenv("manager2"))
MANAGER_EVE = int(os.getenv("managereve"))