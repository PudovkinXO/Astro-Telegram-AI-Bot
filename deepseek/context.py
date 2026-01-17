import time
from collections import deque
from typing import Dict, List

class UserContext:
    def __init__(self, ttl: int = 900, max_messages: int =  4):

        self.ttl = ttl
        self.max_messages = max_messages
        self.storage: Dict[int, tuple[deque, float]] = {}

    def add(self, user_id: int, role: str, content: str):

        if user_id not in self.storage:
            self.storage[user_id] = (deque(maxlen=self.max_messages), time.time())

        messages, _ = self.storage[user_id]
        messages.append({'role': role, 'content': content})
        self.storage[user_id] = (messages, time.time())

    def get(self, user_id: int) -> List[dict]:

        data = self.storage.get(user_id)
        if not data:
            return []
        
        messages, timestamp = data
        if time.time() - timestamp > self.ttl:
            del self.storage[user_id]
            return None

        return list(messages)