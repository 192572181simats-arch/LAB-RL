# Advertisement Selection using Multi-Armed Bandit Algorithms

import random
import math

random.seed(42)

true_ctr = [0.05, 0.10, 0.15, 0.08]

n_arms = len(true_ctr)
n_rounds = 10000
epsilon = 0.1


def run_bandit(algorithm):

    clicks = [0] * n_arms
    impressions = [0] * n_arms

    alpha = [1] * n_arms
    beta = [1] * n_arms

    total_clicks = 0

    for t in range(n_rounds):

        # Epsilon-Greedy
        if algorithm == "Epsilon-Greedy":

            if random.random() < epsilon:
                arm = random.randint(0, n_arms - 1)
            else:
                estimates = [
                    clicks[i] / max(impressions[i], 1)
                    for i in range(n_arms)
                ]
                arm = estimates.index(max(estimates))

        # UCB Algorithm
        elif algorithm == "UCB":

            if t < n_arms:
                arm = t
            else:
                ucb_values = []

                for i in range(n_arms):
                    average = clicks[i] / impressions[i]

                    confidence = math.sqrt(
                        2 * math.log(t + 1) / impressions[i]
                    )

                    ucb_values.append(average + confidence)

                arm = ucb_values.index(max(ucb_values))

        # Thompson Sampling
        elif algorithm == "Thompson Sampling":

            samples = [
                random.betavariate(alpha[i], beta[i])
                for i in range(n_arms)
            ]

            arm = samples.index(max(samples))

        # Generate click response
        reward = 1 if random.random() < true_ctr[arm] else 0

        impressions[arm] += 1
        clicks[arm] += reward
        total_clicks += reward

        # Update Thompson Sampling
        if algorithm == "Thompson Sampling":

            if reward == 1:
                alpha[arm] += 1
            else:
                beta[arm] += 1

    final_ctr = total_clicks / n_rounds

    return final_ctr


# Run all algorithms
algorithms = [
    "Epsilon-Greedy",
    "UCB",
    "Thompson Sampling"
]

results = {}

for algorithm in algorithms:
    ctr = run_bandit(algorithm)
    results[algorithm] = ctr


# Display results
print("Advertisement Selection Results")
print("--------------------------------")

for algorithm in algorithms:
    print(algorithm, ": CTR =", round(results[algorithm], 4))

best_algorithm = max(results, key=results.get)

print("\nBest Algorithm:", best_algorithm)
