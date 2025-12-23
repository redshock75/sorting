import random
import time
from bisect import bisect_left

def binary_search(arr, x):
    left, right = 0, len(arr)-1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def interpolation_search(arr, x):
    left, right = 0, len(arr)-1
    while left <= right and arr[left] <= x <= arr[right]:
        if arr[left] == arr[right]:
            return left if arr[left] == x else -1
        pos = left + (x - arr[left]) * (right - left) // (arr[right] - arr[left])
        if pos < left or pos > right:
            return -1
        if arr[pos] == x:
            return pos
        elif arr[pos] < x:
            left = pos + 1
        else:
            right = pos - 1
    return -1

sizes = [10,20,50,100,200,500,1000,2000,5000,10000]
results = []

for n in sizes:
    trials = 5000 if n<=2000 else 2000
    datasets = []
    targets = []
    for _ in range(trials):
        arr = sorted(random.randint(0, 1000000) for _ in range(n))
        idx = random.randint(0, n-1)
        target = arr[idx]
        datasets.append(arr)
        targets.append(target)
    
    start = time.perf_counter()
    for arr, x in zip(datasets, targets):
        binary_search(arr, x)
    t_bin = (time.perf_counter() - start) / trials
    
    start = time.perf_counter()
    for arr, x in zip(datasets, targets):
        interpolation_search(arr, x)
    t_interp = (time.perf_counter() - start) / trials
    
    start = time.perf_counter()
    for arr, x in zip(datasets, targets):
        bisect_left(arr, x)
    t_bisect = (time.perf_counter() - start) / trials
    
    results.append((n, t_bin, t_interp, t_bisect))

print(results)
