import time
import random
import sys
from subsetsum import exhaustive_search, backtracking, dp_vector, dp_set

def run_benchmark(algorithm_name, func, setup_func):
    print(f"Testing {algorithm_name}...")
    n = 10
    while True:
        # Generate inputs
        S, target = setup_func(n)
        
        start_time = time.time()
        # Set a safe recursion limit for deep backtracking
        sys.setrecursionlimit(max(2000, n*2))
        
        try:
            func(S, target)
        except RecursionError:
            print(f"  FAILED at n={n} due to recursion limit.")
            break
            
        elapsed = time.time() - start_time
        
        print(f"  n={n}: {elapsed:.4f} seconds")
        
        if elapsed > 60:
            print(f"  -> Max size for 1 min: ~{n}")
            break
        
        # Increase n: faster increment for DP
        if "DP" in algorithm_name:
            n += 50
        else:
            n += 2

def setup_random(n):
    # Random values between 1 and 1000
    S = [random.randint(1, 1000) for _ in range(n)]
    target = sum(S) // 2  # Target is half total sum
    return S, target

# Example Usage Block (Uncomment to run)
# run_benchmark("Exhaustive Search", exhaustive_search, setup_random)
# run_benchmark("Backtracking", lambda s, t: backtracking(s, 0, t), setup_random)
# run_benchmark("DP Vector", dp_vector, setup_random)
run_benchmark("DP Set", dp_set, setup_random)