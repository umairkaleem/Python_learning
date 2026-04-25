import random
import copy

board_size = 5

def fitness(chromosome):
    conflicts = 0
    n = len(chromosome)

    for i in range(n):
        for j in range(i+1, n):
            if chromosome[i] == chromosome[j]:
                conflicts += 1
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1

    return -conflicts   


def generate_population(size):
    population = []
    for _ in range(size):
        chromosome = [random.randint(0, board_size-1) for _ in range(board_size)]
        population.append(chromosome)
    return population


def selection(population):
    population = sorted(population, key=lambda x: fitness(x), reverse=True)
    return population[0], population[1]   


def crossover(p1, p2):
    point = random.randint(1, board_size-2)
    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]
    return c1, c2


def mutation(chromosome, rate=0.1):
    for i in range(len(chromosome)):
        if random.random() < rate:
            chromosome[i] = random.randint(0, board_size-1)
    return chromosome


def evaluate(population, offspring):
    combined = population + offspring
    combined = sorted(combined, key=lambda x: fitness(x), reverse=True)
    return combined[:len(population)]   


def print_board(chromosome):
    board = [["." for _ in range(board_size)] for _ in range(board_size)]

    for col, row in enumerate(chromosome):
        board[row][col] = "Q"

    for row in board:
        print(" ".join(row))
    print()


def main():
    population = generate_population(6)

    generation = 0

    while True:
        print(f"Generation {generation}: {population}")

        best = max(population, key=fitness)
        if fitness(best) == 0:
            print("\n Solution Found:", best)
            print_board(best)
            break

        p1, p2 = selection(population)

        c1, c2 = crossover(p1, p2)

        c1 = mutation(c1)
        c2 = mutation(c2)

        population = evaluate(population, [c1, c2])

        generation += 1


if __name__ == "__main__":
    main()