from groq import Groq
from src.core.config import settings

class GroqClientSingleton:
    _instance = None 

    def __new__(cls):
        if cls._instance is None:
            if cls._instance is None:
                cls._instance = Groq(api_key=settings.GROQ_API_KEY)
        return cls._instance

client = GroqClientSingleton()