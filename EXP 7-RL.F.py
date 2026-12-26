from collections import deque

rows, cols = 5, 5
start = (0, 0)
goal = (4, 4)

obstacles = {(1, 2), (2, 2), (3, 2)}

actions = {
    'U': (-1, 0),
    'R': (0, 1),
    'D': (1, 0),
    'L': (0, -1)
}

def create_policy(order):
    policy = {}

    for r in range(rows):
        for c in range(cols):
            state = (r, c)

            if state == goal or state in obstacles:
                continue

            queue = deque([(state, None)])
            visited = {state}

            while queue:
                current, first = queue.popleft()

                if current == goal:
                    policy[state] = first
                    break

                for action in order:
                    dr, dc = actions[action]
                    nr = current[0] + dr
                    nc = current[1] + dc
                    nxt = (nr, nc)

                    if (0 <= nr < rows and 0 <= nc < cols
                        and nxt not in obstacles and nxt not in visited):

                        visited.add(nxt)
                        new_first = action if first is None else first
                        queue.append((nxt, new_first))

    return policy


def evaluate_policy(policy):
    V = [[0.0 for _ in range(cols)] for _ in range(rows)]

    while True:
        delta = 0

        for r in range(rows):
            for c in range(cols):
                state = (r, c)

                if state == goal or state in obstacles:
                    continue

                old = V[r][c]
                action = policy[state]

                dr, dc = actions[action]
                nr, nc = r + dr, c + dc

                if (nr, nc) == goal:
                    V[r][c] = 10
                else:
                    V[r][c] = -1 + 0.9 * V[nr][nc]

                delta = max(delta, abs(old - V[r][c]))

        if delta < 0.000001:
            break

    return V


print("WAREHOUSE DELIVERY ROBOT")
print("-------------------------")
print("Step 1: Create 5 x 5 warehouse grid")
print("Step 2: Set starting point:", start)
print("Step 3: Set delivery point:", goal)
print("Step 4: Place obstacles:", obstacles)
print("Step 5: Define movement actions: U, D, L, R")

policy1 = create_policy(['R', 'D', 'L', 'U'])
policy2 = create_policy(['D', 'R', 'U', 'L'])

print("\nStep 6: Apply Right-First Policy")
V1 = evaluate_policy(policy1)

print("Step 7: Right-First State Values")
for row in V1:
    print([round(x, 2) for x in row])

print("\nStep 8: Apply Down-First Policy")
V2 = evaluate_policy(policy2)

print("Step 9: Down-First State Values")
for row in V2:
    print([round(x, 2) for x in row])

print("\nStep 10: Compare Both Policies")
print("Both policies use shortest paths in this example.")

print("\nG = Delivery Point")
print("X = Obstacle")
print("U = Up, D = Down, L = Left, R = Right")
