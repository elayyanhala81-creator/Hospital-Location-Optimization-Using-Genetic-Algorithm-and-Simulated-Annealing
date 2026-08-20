import random

from data_loader import load_population, load_candidates
from cost_function import calculate_cost

populationSize = 200
generations = 100
mutationRate = 0.05


def create_population(populationSize, numOfCandidates):
    population = []

    for _ in range(populationSize):
        solution = []

        for _ in range(numOfCandidates):
            individual = random.randint(0, 1)
            solution.append(individual)

        population.append(solution)

    return population


def evaluate_population(population_solutions, population_points, candidates, lambda_cost):
    costs = []

    for solution in population_solutions:
        cost = calculate_cost(solution, population_points, candidates, lambda_cost)
        costs.append(cost)

    return costs


# AFTER - only needs costs
def select_parent(costs, tournament_size=3):
    actual_tournament_size = min(tournament_size, len(costs))
    selected_indexes = random.sample(range(len(costs)), actual_tournament_size)
    best_index = selected_indexes[0]
    for index in selected_indexes:
        if costs[index] < costs[best_index]:
            best_index = index
    return best_index


def crossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    # FIX Bug 4: removed noisy print
    return child1, child2


def mutate(child, mutation_rate):  # FIX Bug 5: accept mutation_rate as parameter
    mutatedChild = child[:]

    for i in range(len(mutatedChild)):
        if random.random() < mutation_rate:
            mutatedChild[i] = 1 - mutatedChild[i]
    # FIX Bug 4: removed noisy print

    if sum(mutatedChild) == 0:
        mutatedChild[random.randint(0, len(mutatedChild) - 1)] = 1

    return mutatedChild


population_points = load_population()
candidates = load_candidates()


def genetic_algorithm(population_points, candidates, populationSize, generations, lambda_cost, mutation_rate=mutationRate):

    new_population = create_population(populationSize, len(candidates))  # FIX Bug 1: initialize here, not outside

    for gen in range(generations):
        temporary_population = []
        costs = evaluate_population(new_population, population_points, candidates, lambda_cost)  # FIX Bug 2: evaluate once per generation

        remaining_indexes = list(range(len(new_population)))  # FIX Bug 2: track by index

        while len(remaining_indexes) >= 2:
            # FIX Bug 2 & 3: select by index, avoid same-index parents
            idx1 = select_parent([costs[i] for i in remaining_indexes])
            parent1_index = remaining_indexes[idx1]
            remaining_without_parent1 = [i for i in remaining_indexes if i != parent1_index]
            idx2 = select_parent([costs[i] for i in remaining_without_parent1])
            parent2_index = remaining_without_parent1[idx2]
            parent1 = new_population[parent1_index]
            parent2 = new_population[parent2_index]

            # FIX Bug 2: remove by index value from remaining list, not by solution value
            remaining_indexes.remove(parent1_index)
            remaining_indexes.remove(parent2_index)

            child1, child2 = crossover(parent1, parent2)

            mutated_child1 = mutate(child1, mutation_rate)  # FIX Bug 5: pass mutation_rate
            mutated_child2 = mutate(child2, mutation_rate)

            cost_child1 = calculate_cost(mutated_child1, population_points, candidates, lambda_cost)
            cost_child2 = calculate_cost(mutated_child2, population_points, candidates, lambda_cost)

            options = [
                (parent1, costs[parent1_index]),
                (mutated_child1, cost_child1),
                (parent2, costs[parent2_index]),
                (mutated_child2, cost_child2)
            ]
            options_costs_sorted = sorted(options, key=lambda x: x[1])

            temporary_population.append(options_costs_sorted[0][0])
            temporary_population.append(options_costs_sorted[1][0])
            
        best_gen_cost = min(calculate_cost(sol, population_points, candidates, lambda_cost) for sol in temporary_population)
        print(f"Generation {gen+1} | Best Cost: {best_gen_cost:.2f}")
    
        new_population = temporary_population  # FIX Bug 1: properly update population each generation

    best_solution = min(new_population, key=lambda sol: calculate_cost(sol, population_points, candidates, lambda_cost))
    best_cost = calculate_cost(best_solution, population_points, candidates, lambda_cost)

    return best_solution, best_cost

if __name__ == "__main__":

    best_solution, best_cost = genetic_algorithm(population_points,candidates,populationSize,generations, lambda_cost=1.0)
    print("Best Solution:", best_solution)
    print("Selected Hospitals:", sum(best_solution))
    print("Best Cost:", best_cost)