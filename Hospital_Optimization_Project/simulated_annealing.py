import random
import math
from data_loader import load_population, load_candidates
from cost_function import calculate_cost

def initial_solution(number_of_candidates):
    solution = []

    for _ in range(number_of_candidates):
        bit = random.randint(0, 1)
        solution.append(bit)

    if sum(solution) == 0:
        random_index = random.randint(0, number_of_candidates - 1)
        solution[random_index] = 1

    return solution

def generate_neighbor(current_solution):
    neighbor = current_solution.copy()

    random_index = random.randint(0, len(neighbor) - 1)

    if neighbor[random_index] == 0:
        neighbor[random_index] = 1
    else:
        neighbor[random_index] = 0

    if sum(neighbor) == 0:
        neighbor[random_index] = 1

    return neighbor

def simulated_annealing(population, candidates, lambda_cost):
    current_solution = initial_solution(len(candidates))

    current_cost = calculate_cost(
        current_solution,
        population,
        candidates,
        lambda_cost
    )

    best_solution = current_solution.copy()
    best_cost = current_cost

    temperature = 1000
    cooling_rate = 0.95
    iteration = 1

    while temperature > 1:
        neighbor = generate_neighbor(current_solution)

        neighbor_cost = calculate_cost(
            neighbor,
            population,
            candidates,
            lambda_cost
        )

        delta_energy = neighbor_cost - current_cost

        print("\n==============================")
        print("Iteration:", iteration)
        print("Temperature:", temperature)
        print("Current Cost:", current_cost)
        print("Neighbor Cost:", neighbor_cost)

        if delta_energy < 0:
            current_solution = neighbor
            current_cost = neighbor_cost

            print("Neighbor accepted because it is better.")

        else:
            probability = math.exp(-delta_energy / temperature)
            random_number = random.random()

            print("Delta Energy:", delta_energy)
            print("Acceptance Probability:", probability)
            print("Random Number:", random_number)

            if random_number < probability:
                current_solution = neighbor
                current_cost = neighbor_cost

                print("Worse neighbor accepted.")

            else:
                print("Worse neighbor rejected.")

        if current_cost < best_cost:
            best_solution = current_solution.copy()
            best_cost = current_cost

            print("New BEST solution found!")
            print("Best Cost:", best_cost)

        print("Current Cost After Decision:", current_cost)
        print("Best Cost So Far:", best_cost)

        temperature = temperature * cooling_rate
        iteration += 1

    return best_solution, best_cost


if __name__ == "__main__":
    population = load_population()
    candidates = load_candidates()

    lambda_cost = 10

    best_solution, best_cost = simulated_annealing(
        population,
        candidates,
        lambda_cost
    )

    print("\n===================================")
    print("Simulated Annealing Finished")
    print("Best Cost Found:", best_cost)
    print("Selected Hospitals:", sum(best_solution))
    print("Best Solution:")
    print(best_solution)