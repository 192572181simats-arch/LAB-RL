# Warehouse Robot Navigation using Bellman Equations

from collections import deque

rows, cols = 5, 5

start = (0, 0)
goal = (4, 4)

obstacles = {
    (1, 2),
    (2, 2),
    (3, 2)
}

gamma = 0.9
theta = 0.000001

actions = {
    'U': (-1, 0),
    'R': (0, 1),
    'D': (1, 0),
    'L': (0, -1)
}


# Generate navigation policy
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

                current, first_action = queue.popleft()

                if current == goal:
                    policy[state] = first_action
                    break

                for action in order:

                    dr, dc = actions[action]

                    nr = current[0] + dr
                    nc = current[1] + dc

                    next_state = (nr, nc)

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        next_state not in obstacles and
                        next_state not in visited):

                        visited.add(next_state)

                        if first_action is None:
                            new_first = action
                        else:
                            new_first = first_action

                        queue.append((next_state, new_first))

    return policy


# Bellman policy evaluation
def evaluate_policy(policy):

    V = [[0.0 for c in range(cols)]
         for r in range(rows)]

    while True:

        delta = 0

        for r in range(rows):
            for c in range(cols):

                state = (r, c)

                if state == goal or state in obstacles:
                    continue

                old_value = V[r][c]

                action = policy[state]

                dr, dc = actions[action]

                nr = r + dr
                nc = c + dc

                if (nr, nc) == goal:
                    new_value = 10
                else:
                    new_value = -1 + gamma * V[nr][nc]

                V[r][c] = new_value

                delta = max(
                    delta,
                    abs(old_value - new_value)
                )

        if delta < theta:
            break

    return V


# Create two policies
policy1 = create_policy(['R', 'D', 'L', 'U'])
policy2 = create_policy(['D', 'R', 'U', 'L'])

# Evaluate policies
V1 = evaluate_policy(policy1)
V2 = evaluate_policy(policy2)


# Display results
print("Policy 1 - Right First")

for row in V1:
    print([round(x, 2) for x in row])

print("\nPolicy 2 - Down First")

for row in V2:
    print([round(x, 2) for x in row])

print("\nG = Delivery Point")
print("X = Obstacle")
