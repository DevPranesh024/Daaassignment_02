item_weights = [2, 3, 4, 5, 9, 7]
item_values = [3, 4, 5, 8, 10, 6]
max_capacity = 15

num_items = len(item_weights)
max_value = 0
optimal_set = None

for subset in range(1 << num_items):  # 2^n subsets
    current_weight = current_value = 0
    for idx in range(num_items):
        if subset & (1 << idx):  # if bit idx is set, include that item
            current_weight += item_weights[idx]
            current_value += item_values[idx]
    if current_weight <= max_capacity and current_value > max_value:
        max_value = current_value
        optimal_set = subset

print("Maximum value:", max_value)
print("Chosen items:", [idx for idx in range(num_items) if optimal_set & (1 << idx)])
