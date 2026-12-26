import random

# DELIVERY DRONE USING POLICY ITERATION

ROWS = 4
COLS = 4

WAREHOUSE = (0, 0)

DELIVERIES = [
    (0, 3),
    (2, 2)
]

GOAL = (3, 3)

OBSTACLES = {
    (1, 1),
    (2, 1)
}

ACTIONS = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

GAMMA = 0.9
THETA = 0.001

N = len(DELIVERIES)

ALL_DELIVERED = (1 << N) - 1

# -----------------------------------------
# STATE REPRESENTATION
# (position, delivery_mask)
# -----------------------------------------

STATES = []

for r in range(ROWS):
    for c in range(COLS):

        position = (r, c)

        if position in OBSTACLES:
            continue

        for mask in range(1 << N):
            STATES.append((position, mask))


def terminal(state):

    position, mask = state

    return (
        position == GOAL
        and mask == ALL_DELIVERED
    )


# -----------------------------------------
# ENVIRONMENT TRANSITION
# -----------------------------------------

def transition(state, action):

    position, mask = state

    if terminal(state):
        return state, 0

    dr, dc = ACTIONS[action]

    nr = position[0] + dr
    nc = position[1] + dc

    nxt = (nr, nc)

    # Boundary and obstacle checking

    if (
        not (0 <= nr < ROWS and 0 <= nc < COLS)
        or nxt in OBSTACLES
    ):

        return state, -5

    reward = -1

    # Check delivery completion

    for i, point in enumerate(DELIVERIES):

        if nxt == point:

            bit = 1 << i

            if not (mask & bit):
                mask |= bit
                reward += 10

    # Final destination

    next_state = (nxt, mask)

    if nxt == GOAL and mask == ALL_DELIVERED:
        reward += 20

    return next_state, reward


# -----------------------------------------
# INITIALIZE RANDOM POLICY AND VALUE
# -----------------------------------------

policy = {}
V = {}

for state in STATES:

    V[state] = 0.0

    if not terminal(state):

        policy[state] = random.choice(
            list(ACTIONS.keys())
        )


# -----------------------------------------
# POLICY ITERATION
# -----------------------------------------

iteration = 0

while True:

    # POLICY EVALUATION

    while True:

        delta = 0

        for state in STATES:

            if terminal(state):
                continue

            action = policy[state]

            next_state, reward = transition(
                state, action
            )

            old_value = V[state]

            new_value = (
                reward + GAMMA * V[next_state]
            )

            V[state] = new_value

            delta = max(
                delta,
                abs(old_value - new_value)
            )

        if delta < THETA:
            break

    # POLICY IMPROVEMENT

    stable = True

    for state in STATES:

        if terminal(state):
            continue

        old_action = policy[state]

        action_values = {}

        for action in ACTIONS:

            next_state, reward = transition(
                state, action
            )

            action_values[action] = (
                reward + GAMMA * V[next_state]
            )

        best_action = max(
            action_values,
            key=action_values.get
        )

        policy[state] = best_action

        if old_action != best_action:
            stable = False

    iteration += 1

    if stable:
        break


# -----------------------------------------
# DISPLAY OPTIMAL POLICY
# -----------------------------------------

print("POLICY ITERATION COMPLETED")

print("Iterations:", iteration)

print("\nOPTIMAL POLICY")

ARROWS = {
    "UP": "^",
    "DOWN": "v",
    "LEFT": "<",
    "RIGHT": ">"
}

for r in range(ROWS):

    row = []

    for c in range(COLS):

        position = (r, c)

        if position in OBSTACLES:
            row.append("X")

        elif position == WAREHOUSE:
            row.append("W")

        elif position == GOAL:
            row.append("G")

        elif position in DELIVERIES:
            row.append("D")

        else:

            # Display policy for no deliveries
            # completed at this position

            state = (position, 0)

            row.append(
                ARROWS[policy[state]]
            )

    print(" ".join(row))


# -----------------------------------------
# SIMULATE OPTIMAL DRONE ROUTE
# -----------------------------------------

print("\nOPTIMAL DRONE ROUTE")

state = (WAREHOUSE, 0)

route = [state]

total_reward = 0

MAX_STEPS = 100

for step in range(MAX_STEPS):

    if terminal(state):
        break

    action = policy[state]

    next_state, reward = transition(
        state, action
    )

    print(
        "Step:", step + 1,
        "Position:", state[0],
        "Action:", action,
        "Reward:", reward
    )

    total_reward += reward

    if next_state == state:

        print("No progress possible.")
        break

    state = next_state

    route.append(state)


# -----------------------------------------
# FINAL RESULT
# -----------------------------------------

print("\nFINAL DRONE ROUTE")

for position, mask in route:

    print(
        "Location:", position,
        "Delivered:", bin(mask).count("1")
    )

print("\nTotal Reward:", total_reward)

if terminal(state):

    print("SUCCESS: ALL DELIVERIES COMPLETED!")

else:

    print("Delivery route incomplete.")
