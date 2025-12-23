import time
import threading

class RateLimiter:

    def __init__(self, bucket_size: int, refill_rate: float):
        self.bucket_size = bucket_size
        self.refill_rate = refill_rate
        self.tokens = self.bucket_size
        self.last_refill_timestamp = time.time()
        self.lock = threading.Lock()
        
    
    def allow_request(self, token_requested: int = 1):
        with self.lock:
            self._refill()

            if self.tokens >= token_requested:
                self.tokens -= token_requested
                return True
            
            return False
    
    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill_timestamp
        
        new_tokens = elapsed * self.refill_rate

        if new_tokens > 0:
            self.tokens = min(self.bucket_size, self.tokens + new_tokens)
            self.last_refill_timestamp = now
