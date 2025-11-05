import random
import time

def zoek_lineair(a, t):
    for x in a:
        if x == t:
            return True
    return False

def zoek_binair(a, t, low, high):
    if low > high:
        return False
    mid = (low + high) // 2
    if a[mid] == t:
        return True
    elif a[mid] > t:
        return zoek_binair(a, t, low, mid - 1)
    else:
        return zoek_binair(a, t, mid + 1, high)

arr = [random.randint(1, 20000) for _ in range(10000)]
arr.sort()

target = arr[random.randint(0, len(arr)-1)]
print("Zoek:", target)

start = time.time()
zoek_lineair(arr, target)
print("Lineair:", time.time() - start)

start = time.time()
zoek_binair(arr, target, 0, len(arr)-1)
print("Binair:", time.time() - start)
