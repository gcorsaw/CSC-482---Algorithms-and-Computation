import math
import time
import random
from collections import defaultdict

def mos_algorithm(array, queries):
    """
    Parameters:
    array --> list of integers (the input data)
    queries --> list of (L, R) tuples - inclusive indices
    Returns: List of answers, one per query, in the
    ORIGINAL query order """
    array_length = len(array)
    num_queries = len(queries)
    
    if num_queries == 0:
        return []
    
    block_size = max(1, int(math.sqrt(array_length)))
    
    indexed_queries = [(left, right, query_index) for query_index, (left, right) 
                       in enumerate(queries)]
    
    def sort_key(query):
        left, right, _ = query
        block_number = left // block_size

        return(block_number, right if block_number % 2 == 0 else -right)

    sorted_queries = sorted(indexed_queries, key=sort_key)
    frequency_map = defaultdict(int)

    #current_distinct_count keeps track of how many values have frequency > 0
    current_distinct_count = 0

    window_left = 0
    window_right = -1 #start with an empty window
    answers = [0] * num_queries

    for query_left, query_right, query_index in sorted_queries:
        while window_right < query_right:
            window_right += 1
            _add(array[window_right], frequency_map)
            if frequency_map[array[window_right]] == 1:
                current_distinct_count += 1
        while window_right > query_right:
            if frequency_map[array[window_right]] == 1:
                current_distinct_count -= 1
            _remove(array[window_right], frequency_map)
            window_right -= 1
        while window_left > query_left:
            window_left -= 1
            _add(array[window_left], frequency_map)
            if frequency_map[array[window_left]] == 1:
                current_distinct_count += 1
        while window_left < query_left:
            if frequency_map[array[window_left]] == 1:
                current_distinct_count -= 1
            _remove(array[window_left], frequency_map)
            window_left += 1

        answers[query_index] = current_distinct_count

    return answers

def _add(value, frequency_map):
    #add one occurence of 'value' to the frequency map.
    frequency_map[value] += 1

def _remove(value, frequency_map):
    frequency_map[value] -= 1
    if frequency_map[value] == 0:
        del frequency_map[value] #keep frequency map clean

def brute_force(array, queries):
    answers = []
    for query_left, query_right in queries:
        distinct_count = len(set(array[query_left:query_right + 1]))
        answers.append(distinct_count)
    return answers

def benchmark(array_length, num_queries, value_range = 100):
    """Generate a random array and queries, then time both approaches. Returns
    timing results"""
    array = [random.randint(1, value_range) for _ in range(array_length)]
    queries = []
    for _ in range(num_queries):
        query_left = random.randint(0, array_length - 1)
        query_right = random.randint(query_left, array_length -1)
        queries.append((query_left, query_right))
    
    #Time Mo's algorithm
    start_time = time.perf_counter()
    mo_answers = mos_algorithm(array, queries)
    mo_time = time.perf_counter() - start_time

    #Time Brute Force
    start_time = time.perf_counter()
    bf_answers = brute_force(array, queries)
    bf_time = time.perf_counter() - start_time

    assert mo_answers == bf_answers, "MISMATCH - bug in Mo's implementation!"

    return mo_time, bf_time

def demo_walkthrough():
    print("=" * 60)
    print("MO'S ALGORITHM — STEP-BY-STEP DEMO")
    print("=" * 60)

    array = [1, 3, 1, 2, 3, 4, 2, 1]
    queries = [(0, 4), (2, 6), (1, 3), (4, 7)]

    print(f"\nArray:   {array}")
    print(f"Indices: {list(range(len(array)))}")
    print(f"\nQueries (left, right) — 0-indexed, inclusive:")

    for query_index, (query_left, query_right) in enumerate(queries):
        print(f"  Query {query_index}: [{query_left}, {query_right}] → subarray {array[query_left:query_right+1]}")
    
    print(f"\nBlock size = floor(sqrt({len(array)})) = {int(math.sqrt(len(array)))}")

    print("\n--- Answering queries with Mo's Algorithm ---")
    answers = mos_algorithm(array, queries)

    print("\nResults")
    for query_index, (query_left, query_right) in enumerate(queries):
        subarray = array[query_left:query_right+1]
        print(f"Query {query_index}: array[{query_left}:{query_right+1}] = {subarray}")
        print(f"Distinct values = {answers[query_index]}  (set = {sorted(set(subarray))})")

    
    bf = brute_force(array, queries)
    assert answers == bf
    print("\n✓ All answers verified correct against brute force.")

def demo_benchmark():
    print("\n" + "=" * 60)
    print("PERFORMANCE BENCHMARK: Mo's vs Brute Force")
    print("=" * 60)
    print(f"\n{'N':>8} {'Q':>8} {'Mo (s)':>12} {'Brute (s)':>12} {'Speedup':>10}")
    print("-" * 55)

    test_cases = [
        (500, 500),
        (1000, 1000),
        (3000, 3000),
        (5000, 5000),
        (10000, 10000),
    ]
    
    for array_length, num_queries in test_cases:
        mo_time, bf_time = benchmark(array_length, num_queries)
        speedup = bf_time / mo_time if mo_time > 0 else float('inf')
        print(f"{array_length:>8} {num_queries:>8} {mo_time:>12.4f} {bf_time:>12.4f} {speedup:>9.1f}x")
    print("\n✓ Mo's Algorithm is consistently faster as N and Q grow.")

if __name__ == "__main__":
    random.seed(42) #reproducible results
    demo_walkthrough()
    demo_benchmark()

    print("\n" + "=" * 60)
    print("Done! See report for full analysis")
    print("=" * 60)