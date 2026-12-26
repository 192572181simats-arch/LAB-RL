import random
from collections import deque

# SMART CLEANING ROBOT USING MDP

ROWS = 4
COLS = 4

START = (0, 0)

OBSTACLES = {
    (1, 1),
    (2, 2)
}

ACTIONS = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

MAX_STEPS = 150

# All accessible cells
CELLS = [
    (r, c)
    for r in range(ROWS)
    for c in range(COLS)
    if (r, c) not in OBSTACLES
]

CELL_INDEX = {
    cell: i for i, cell in enumerate(CELLS)
}

ALL_CLEANED = (1 << len(CELLS)) - 1


class CleaningRobot:

    def reset(self):
        self.position = START
        self.cleaned = 0
        self.reward = 0
        self.steps = 0

    def step(self, action):

        if action == "CLEAN":

            index = CELL_INDEX[self.position]
            bit = 1 << index

            if not (self.cleaned & bit):
                self.cleaned |= bit
                reward = 10
            else:
                reward = -0.1

        else:
            dr, dc = ACTIONS[action]

            nr = self.position[0] + dr
            nc = self.position[1] + dc

            new_position = (nr, nc)

            if (
                0 <= nr < ROWS
                and 0 <= nc < COLS
                and new_position not in OBSTACLES
            ):
                self.position = new_position
                reward = -0.1
            else:
                reward = -1

        self.reward += reward
        self.steps += 1

        done = self.cleaned == ALL_CLEANED

        return reward, done

    def display(self):

        for r in range(ROWS):
            row = []

            for c in range(COLS):
                cell = (r, c)

                if cell == self.position:
                    row.append("R")

                elif cell in OBSTACLES:
                    row.append("X")

                elif self.cleaned & (
                    1 << CELL_INDEX[cell]
                ):
                    row.append("C")

                else:
                    row.append("D")

            print(" ".join(row))

        print()


# Find shortest path to nearest dirty cell

def nearest_dirty_path(robot):

    queue = deque([(robot.position, [])])
    visited = {robot.position}

    while queue:

        position, path = queue.popleft()

        index = CELL_INDEX[position]
        bit = 1 << index

        if not (robot.cleaned & bit):
            return path

        for action, (dr, dc) in ACTIONS.items():

            nr = position[0] + dr
            nc = position[1] + dc

            nxt = (nr, nc)

            if (
                0 <= nr < ROWS
                and 0 <= nc < COLS
                and nxt not in OBSTACLES
                and nxt not in visited
            ):

                visited.add(nxt)
                queue.append(
                    (nxt, path + [action])
                )

    return []


# Random Policy

def random_policy(robot):

    index = CELL_INDEX[robot.position]
    bit = 1 << index

    if not (robot.cleaned & bit):
        return "CLEAN"

    return random.choice(
        list(ACTIONS.keys())
    )


# Greedy Cleaning Policy

def greedy_policy(robot):

    index = CELL_INDEX[robot.position]
    bit = 1 << index

    if not (robot.cleaned & bit):
        return "CLEAN"

    path = nearest_dirty_path(robot)

    if path:
        return path[0]

    return "CLEAN"


# Simulate a policy

def simulate(policy, policy_name):

    robot = CleaningRobot()
    robot.reset()

    print("\n", policy_name)
    print("Initial Environment:")

    robot.display()

    while robot.steps < MAX_STEPS:

        if robot.cleaned == ALL_CLEANED:
            break

        action = policy(robot)

        reward, done = robot.step(action)

        if done:
            break

    print("Final Environment:")
    robot.display()

    cleaned_count = robot.cleaned.bit_count()

    print("Policy:", policy_name)
    print("Steps:", robot.steps)
    print("Cleaned Cells:", cleaned_count)
    print("Total Accessible Cells:", len(CELLS))
    print("Total Reward:", round(robot.reward, 2))

    if done:
        print("Status: ALL CELLS CLEANED")
    else:
        print("Status: CLEANING INCOMPLETE")

    return robot.steps, robot.reward, cleaned_count


# Compare policies

random_result = simulate(
    random_policy, "RANDOM POLICY"
)

greedy_result = simulate(
    greedy_policy, "GREEDY CLEANING POLICY"
)

print("\nPOLICY COMPARISON")

print("Random Policy:")
print("Steps:", random_result[0])
print("Reward:", round(random_result[1], 2))

print("\nGreedy Policy:")
print("Steps:", greedy_result[0])
print("Reward:", round(greedy_result[1], 2))
