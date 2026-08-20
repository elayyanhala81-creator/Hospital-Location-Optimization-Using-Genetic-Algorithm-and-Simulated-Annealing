import math


def distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def calculate_cost(solution, population, candidates, lambda_cost):
    selected_hospitals = []

    for i in range(len(solution)):
        if solution[i] == 1:
            selected_hospitals.append(candidates[i])

    if len(selected_hospitals) == 0:
        return float("inf")

    total_distance_cost = 0

    for person in population:
        px, py, weight = person
        population_location = (px, py)

        nearest_distance = float("inf")

        for hospital in selected_hospitals:
            d = distance(population_location, hospital)

            if d < nearest_distance:
                nearest_distance = d

        total_distance_cost += weight * nearest_distance

    hospital_cost = lambda_cost * len(selected_hospitals)

    total_cost = total_distance_cost + hospital_cost

    return total_cost

def calculate_total_distance(solution, population, candidates):
    selected_hospitals = []

    for i in range(len(solution)):
        if solution[i] == 1:
            selected_hospitals.append(candidates[i])

    if len(selected_hospitals) == 0:
        return float("inf")

    total_distance_cost = 0

    for person in population:
        px, py, weight = person
        population_location = (px, py)

        nearest_distance = float("inf")

        for hospital in selected_hospitals:
            d = distance(population_location, hospital)

            if d < nearest_distance:
                nearest_distance = d

        total_distance_cost += weight * nearest_distance

    return total_distance_cost