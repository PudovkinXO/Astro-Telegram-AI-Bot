import time
from typing import Dict, Optional

class UserContext:
    def __init__(self, ttl: int = 600):
        self.ttl = ttl
        self.storage: Dict[int, tuple[str, float]] = {}

    def set(self, user_id: int, text: str):
        self.storage[user_id] = (text, time.time())

    def get(self, user_id: int) -> Optional[str]:
        data = self.storage.get(user_id)
        if not data:
            return None
        
        text, timestamp = data
        if time.time() - timestamp > self.ttl:
            del self.storage[user_id]
            return None
        
        return text