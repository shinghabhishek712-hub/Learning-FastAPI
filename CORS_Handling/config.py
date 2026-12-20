import os
from dotenv import load_dotenv

load_dotenv()
class Setting:
    origins=os.getenv("ORIGINS")
    secret_key=os.getenv("Secret_key")
    DB_url=os.getenv("DB_URL")

settings=Setting()