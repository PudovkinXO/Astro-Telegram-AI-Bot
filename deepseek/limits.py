from datetime import datetime, timedelta
from collections import defaultdict

request_limits = 35
time_window = 60

class RateLimiter:
    def __init__(self):
        self.requests = defaultdict(list)

    def is_allowed(self, user_id):
        current_time = datetime.now()
        window_start = current_time - timedelta(minutes=time_window)

        self.requests[user_id] = [req_time for req_time in self.requests[user_id] if req_time > window_start]

        if len(self.requests[user_id]) < request_limits:
            self.requests[user_id].append(current_time)
            return True
        else:
            return False