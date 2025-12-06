import time
import random
from maxsubsetsum import dp_vector, approximation

def generate_test_case(n):
    # Generate random numbers
    S = [random.randint(100, 1000) for _ in range(n)]
    t = sum(S) // 2 
    return S, t

def analyze_performance():
    # 1. Define parameters to test
    n_values = [20, 50, 100]
    epsilon_values = [0.5, 0.2, 0.05, 0.01] 
    
    print(f"{'n':<5} | {'Epsilon':<8} | {'Time (s)':<10} | {'Approx Val':<10} | {'Exact Val':<10} | {'Error %':<8}")
    print("-" * 75)

    for n in n_values:
        S, t = generate_test_case(n)
        
        # Calculate EXACT solution once (using DP) for comparison
        # For n=100, t might be huge, so DP might be slow. 
        exact_start = time.time()
        exact_val = dp_vector(S, t) # Using the DP Vector version
        exact_time = time.time() - exact_start
        
        for eps in epsilon_values:
            # Measure Approximation Time
            start_time = time.time()
            approx_val = approximation(S, t, eps)
            duration = time.time() - start_time
            
            # Calculate actual error percentage
            if exact_val > 0:
                error_percent = (exact_val - approx_val) / exact_val * 100
            else:
                error_percent = 0
            
            print(f"{n:<5} | {eps:<8} | {duration:<10.5f} | {approx_val:<10} | {exact_val:<10} | {error_percent:<6.2f}%")

# Run the analysis
analyze_performance()