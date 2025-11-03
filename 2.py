def find_combinations(items, k):
    if k == 0:
        return [[]]
    if len(items) < k:
        return []
    include_item = [[items[0]] + combo for combo in find_combinations(items[1:], k - 1)]
    exclude_item = find_combinations(items[1:], k)
    return include_item + exclude_item


elements = ['A', 'B', 'C']
choose = 2
combinations_result = find_combinations(elements, choose)
print(f"All combinations of {choose} from {elements}:")
for combo in combinations_result:
    print(combo)
