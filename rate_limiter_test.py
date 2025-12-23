import threading
import time
from concurrent.futures import ThreadPoolExecutor
from rate_limiter import RateLimiter

def test_concurrency():
    # Setup: 10 tokens max, refill 1/sec
    limiter = RateLimiter(bucket_size=10, refill_rate=1)
    
    results = []
    
    # Simulate 20 users hitting the same bucket at once
    def task():
        results.append(limiter.allow_request())

    with ThreadPoolExecutor(max_workers=20) as executor:
        for _ in range(20):
            executor.submit(task)

    allowed_count = results.count(True)
    blocked_count = results.count(False)

    print(f"Allowed: {allowed_count}")
    print(f"Blocked: {blocked_count}")
    
    # Assertion: Even with 20 threads, only 10 should have been allowed
    assert allowed_count == 10
    assert blocked_count == 10

test_concurrency()