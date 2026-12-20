import functools
import time

def log_action(func):
    call_count = 0

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal call_count
        call_count += 1
        print(f"[ACTION #{call_count}] Executing '{func.__name__}'...")
        outcome = func(*args, **kwargs)
        print(f"[ACTION #{call_count}] '{func.__name__}' completed.")
        return outcome

    return wrapper

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t_start = time.perf_counter()
        outcome = func(*args, **kwargs)
        elapsed = time.perf_counter() - t_start
        print(f"[PERFORMANCE] '{func.__name__}' finished in {elapsed:.5f} sec.")
        return outcome

    return wrapper
