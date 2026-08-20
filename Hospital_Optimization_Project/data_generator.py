import random
import csv
import os
random.seed(42)

NUM_POPULATION = 100
NUM_CANDIDATES = 100
MIN_COORD = 0
MAX_COORD = 100
MIN_WEIGHT = 1
MAX_WEIGHT = 10

DATA_FOLDER = "data"
POPULATION_FILE = os.path.join(DATA_FOLDER, "population.csv")
CANDIDATES_FILE = os.path.join(DATA_FOLDER, "candidates.csv")


def generate_population_points():
    population = []

    for _ in range(NUM_POPULATION):
        x = random.uniform(MIN_COORD, MAX_COORD)
        y = random.uniform(MIN_COORD, MAX_COORD)
        weight = random.randint(MIN_WEIGHT, MAX_WEIGHT)

        population.append((x, y, weight))

    return population


def generate_candidate_locations():
    candidates = []

    for _ in range(NUM_CANDIDATES):
        x = random.uniform(MIN_COORD, MAX_COORD)
        y = random.uniform(MIN_COORD, MAX_COORD)

        candidates.append((x, y))

    return candidates


def save_population_to_file(population):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    with open(POPULATION_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["x", "y", "weight"])

        for point in population:
            writer.writerow(point)


def save_candidates_to_file(candidates):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    with open(CANDIDATES_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["x", "y"])

        for candidate in candidates:
            writer.writerow(candidate)


def generate_and_save_data():
    population = generate_population_points()
    candidates = generate_candidate_locations()

    save_population_to_file(population)
    save_candidates_to_file(candidates)

    print("Data generated successfully.")
    print(f"Population saved in: {POPULATION_FILE}")
    print(f"Candidates saved in: {CANDIDATES_FILE}")


if __name__ == "__main__":
    generate_and_save_data()