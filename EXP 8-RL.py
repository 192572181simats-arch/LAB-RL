# Autonomous Car Navigation and Traffic Rules

from collections import deque

road_network = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D', 'E'],
    'D': ['F'],
    'E': ['F'],
    'F': []
}

start = 'A'
destination = 'F'


def find_path():
    queue = deque([('A', ['A'])])
    visited = {'A'}

    while queue:
        node, path = queue.popleft()

        if node == destination:
            return path

        for next_node in road_network[node]:
            if next_node not in visited:
                visited.add(next_node)
                queue.append((next_node, path + [next_node]))

    return []


def safe_policy():
    path = find_path()
    time = 0
    steps = 0
    violations = 0
    reward = 0

    print("\nSAFE POLICY")

    for i in range(len(path) - 1):
        current = path[i]
        next_node = path[i + 1]

        if current == 'B' and time % 2 != 0:
            print("WAIT")
            steps += 1
            time += 1
            reward -= 5

        print(current, "->", next_node)

        steps += 1
        time += 1
        reward -= 1

    reward += 10

    print("Path:", path)
    print("Steps:", steps)
    print("Violations:", violations)
    print("Reward:", reward)

    return steps, violations, reward


def unsafe_policy():
    path = find_path()
    time = 0
    steps = 0
    violations = 0
    reward = 0

    print("\nUNSAFE POLICY")

    for i in range(len(path) - 1):
        current = path[i]
        next_node = path[i + 1]

        if current == 'B' and time % 2 != 0:
            print("RED SIGNAL VIOLATION")
            violations += 1
            reward -= 10

        print(current, "->", next_node)

        steps += 1
        time += 1
        reward -= 1

    reward += 10

    print("Path:", path)
    print("Steps:", steps)
    print("Violations:", violations)
    print("Reward:", reward)

    return steps, violations, reward


safe_result = safe_policy()
unsafe_result = unsafe_policy()

print("\nCOMPARISON")
print("Safe:", safe_result)
print("Unsafe:", unsafe_result)
