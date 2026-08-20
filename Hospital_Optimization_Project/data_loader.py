import csv
import os

DATA_FOLDER = "data"
POPULATION_FILE = os.path.join(DATA_FOLDER, "population.csv")
CANDIDATES_FILE = os.path.join(DATA_FOLDER, "candidates.csv")


def load_population():
    population = []

    with open(POPULATION_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            x = float(row["x"])
            y = float(row["y"])
            weight = int(row["weight"])

            population.append((x, y, weight))

    return population


def load_candidates():
    candidates = []

    with open(CANDIDATES_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            x = float(row["x"])
            y = float(row["y"])

            candidates.append((x, y))

    return candidates


if __name__ == "__main__":

    population = load_population()
    candidates = load_candidates()

    print(f"Population data loaded successfully. Total points: {len(population)}")
    print(f"Candidate hospital data loaded successfully. Total locations: {len(candidates)}")

    print("\nFirst population point:")
    print(population[0])

    print("\nFirst candidate hospital:")
    print(candidates[0])