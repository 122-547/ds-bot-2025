from dotenv import load_dotenv
import os
import logging

load_dotenv()

class Config:
    TOKEN = os.getenv("TOKEN")
    URL = os.getenv("URL")
        


