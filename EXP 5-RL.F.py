rows, cols = 4, 4
pickup = (3, 3)

actions = {
    'U': (-1, 0),
    'D': (1, 0),
    'L': (0, -1),
    'R': (0, 1)
}

gamma = 0.9
theta = 0.001

V = [[0.0 for c in range(cols)] for r in range(rows)]


def move(state, action):
    r, c = state
    dr, dc = actions[action]

    nr, nc = r + dr, c + dc

    if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
        return state, -5

    if (nr, nc) == pickup:
        return (nr, nc), 10

    return (nr, nc), -1


# Value Iteration
while True:
    delta = 0

    for r in range(rows):
        for c in range(cols):

            state = (r, c)

            if state == pickup:
                continue

            old_value = V[r][c]
            action_values = []

            for action in actions:
                next_state, reward = move(state, action)

                if next_state == pickup:
                    value = reward
                else:
                    nr, nc = next_state
                    value = reward + gamma * V[nr][nc]

                action_values.append(value)

            V[r][c] = max(action_values)
            delta = max(delta, abs(old_value - V[r][c]))

    if delta < theta:
        break


# Display state values
print("Optimal State Values:")

for row in V:
    print([round(x, 2) for x in row])


# Display optimal policy
print("\nOptimal Taxi Dispatch Policy:")

for r in range(rows):
    for c in range(cols):

        state = (r, c)

        if state == pickup:
            print("P", end="  ")
            continue

        best_action = None
        best_value = float('-inf')

        for action in actions:
            next_state, reward = move(state, action)

            if next_state == pickup:
                value = reward
            else:
                nr, nc = next_state
                value = reward + gamma * V[nr][nc]

            if value > best_value:
                best_value = value
                best_action = action

        print(best_action, end="  ")

    print()

print("\nP = Passenger Pick-up Point")
print("U = Up, D = Down, L = Left, R = Right")
