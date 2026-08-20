import time
import statistics

from data_loader import load_population, load_candidates
from cost_function import calculate_total_distance
from simulated_annealing import simulated_annealing
from genetic_algorithm import genetic_algorithm, populationSize, generations, mutationRate


def run_algorithm_multiple_times(algorithm_name, algorithm_function, population, candidates, lambda_cost, runs=5):
    costs = []
    runtimes = []
    hospitals_counts = []
    travel_distances = []

    for run in range(runs):
        start_time = time.time()

        if algorithm_name == "GA":
            solution, cost = algorithm_function(
                population,
                candidates,
                populationSize,
                generations,
                lambda_cost,
                mutationRate
            )
        else:
            solution, cost = algorithm_function(
                population,
                candidates,
                lambda_cost
            )

        end_time = time.time()

        costs.append(cost)
        runtimes.append(end_time - start_time)
        hospitals_counts.append(sum(solution))
        travel_distances.append(
            calculate_total_distance(solution, population, candidates)
        )

    return {
        "average_cost": statistics.mean(costs),
        "cost_variance": statistics.variance(costs) if len(costs) > 1 else 0,
        "average_runtime": statistics.mean(runtimes),
        "average_hospitals": statistics.mean(hospitals_counts),
        "average_travel_distance": statistics.mean(travel_distances)
    }


def main():
    population = load_population()
    candidates = load_candidates()

    lambda_values = [1, 10, 50, 100]
    runs = 5

    for lambda_cost in lambda_values:
        print("\n===================================")
        print("Lambda:", lambda_cost)

        sa_results = run_algorithm_multiple_times(
            "SA",
            simulated_annealing,
            population,
            candidates,
            lambda_cost,
            runs
        )

        ga_results = run_algorithm_multiple_times(
            "GA",
            genetic_algorithm,
            population,
            candidates,
            lambda_cost,
            runs
        )

        print("\nSimulated Annealing:")
        print(sa_results)

        print("\nGenetic Algorithm:")
        print(ga_results)


if __name__ == "__main__":
    main()