import os
from dotenv import load_dotenv

load_dotenv("../.env")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://booking_user:booking_pass@localhost:5433/bookingops_db"
)

