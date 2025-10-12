import os

# In a real application, use a more secure key and load it from environment variables
SECRET_KEY = os.getenv("SECRET_KEY", "a_very_secret_key")
ALGORITHM = "HS256"