def get_combinations(elements, k):
    if k == 0:
        return [[]]
    if len(elements) < k:
        return []
    include_current = [[elements[0]] + subset for subset in get_combinations(elements[1:], k - 1)]
    exclude_current = get_combinations(elements[1:], k)
    return include_current + exclude_current

item_weights = [2, 3, 4, 5, 9, 7]
item_values = [3, 4, 5, 8, 10, 6]
max_capacity = 15

total_items = len(item_weights)
indices = list(range(total_items))
max_value = 0
selected_items = []

for k in range(1, total_items + 1):
    for group in get_combinations(indices, k):
        total_weight = sum(item_weights[i] for i in group)
        total_value = sum(item_values[i] for i in group)
        if total_weight <= max_capacity and total_value > max_value:
            max_value = total_value
            selected_items = group

print("Maximum value:", max_value)
print("Selected item indices:", selected_items)
