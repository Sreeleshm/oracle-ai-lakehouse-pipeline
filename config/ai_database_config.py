import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = "ADMIN"

PASSWORD = "Sreeleshatp@2000"

HOST = "adb.ap-hyderabad-1.oraclecloud.com"

TNS_ALIAS = "etldatalake_low"

PORT = 1522

SERVICE_NAME = "g83f35e643d88b8_etldatalake_low.adb.oraclecloud.com"

WALLET_LOCATION = os.getenv("DB_WALLET_LOCATION")

WALLET_PASSWORD = "etldatalakewallet@123"
