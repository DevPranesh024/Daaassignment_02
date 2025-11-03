def all_permutations(nodes):
    if len(nodes) == 0:
        return [[]]
    results = []
    for i in range(len(nodes)):
        remaining = nodes[:i] + nodes[i+1:]
        for perm in all_permutations(remaining):
            results.append([nodes[i]] + perm)
    return results

distance_matrix = [
    [0, 2, 9, 10, 7],
    [2, 0, 6, 4, 3],
    [9, 6, 0, 8, 5],
    [10, 4, 8, 0, 6],
    [7, 3, 5, 6, 0]
]

node_list = [0, 1, 2, 3, 4]
routes = all_permutations(node_list)
lowest_cost = float('inf')
optimal_route = None

for route in routes:
    total_cost = 0
    for i in range(len(route) - 1):
        total_cost += distance_matrix[route[i]][route[i+1]]
    total_cost += distance_matrix[route[-1]][route[0]]
    if total_cost < lowest_cost:
        lowest_cost = total_cost
        optimal_route = route

print("Optimal Route:", optimal_route, "Total Cost:", lowest_cost)
