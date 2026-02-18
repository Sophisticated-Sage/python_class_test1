#Question 1
items = [("A", 90), ("B", 95), ("C", 95), ("D", 85)]
k = 2

#Expected output -> [("B", 95), ("C", 95)]

def top_k(items, k):
    items.sort(key=lambda x: x[1], reverse=True)
    return items[:k]

print(top_k(items, k))

#Question 2
pairs = [("sports","win"), ("sports","win"), ("tech","ai")]

#Expected output {"sports": {"win": 2}, "tech": {"ai": 1}}

def count_by_category(pairs):
    d = {}
    for k, v in pairs:
        if k not in d:
            d[k] = {}
        d[k][v] = d[k].get(v, 0) + 1
    return d

print(count_by_category(pairs))

#Question 3
nums = [3, 0, 1]

# Expected output -> 2

def missing_number(nums):
    n = len(nums)
    total = n * (n + 1) / 2
    return int(total - sum(nums))

print(missing_number(nums))

#Question 4
def add_unique(x, seen=set()):
    if x not in seen:
        seen.add(x)
    return list(seen)

print(add_unique(2)) 
#Expected output -> [1] [2]

