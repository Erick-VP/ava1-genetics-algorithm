import random

NFE_final = 0 #quantidade de avaliações da função
F_OTIMO = -1.0316

max_generations = 1000
alpha = 0.8

size_population = 100

def create_individual():
    x1 = random.uniform(-5, 5)
    x2 = random.uniform(-5, 5)
    return [x1, x2]

def fitness_function(individual):
    x1 = individual[0]
    x2 = individual[1]

    resultado = 4 * (x1**2) - 2.1 * (x1**4) + (1/3) * (x1**6) + (x1 * x2) - 4 * (x2**2) + 4 * (x2**4)

    global NFE_final
    NFE_final += 1

    return resultado

def selection(population, evaluations):
    tournament_size = 3
    tournament = random.sample(list(zip(population, evaluations)), tournament_size)
    tournament.sort(key=lambda x: x[1])
    return tournament[0][0]

def crossover(parent1, parent2):
    child = [alpha * parent1[0] + (1 - alpha) * parent2[0],
             alpha * parent1[1] + (1 - alpha) * parent2[1]]
    return child

def mutation(individual):
    mutation_rate = 0.1
    if random.random() < mutation_rate:
        individual[0] += random.uniform(-1, 1)
        individual[0] = max(-5, min(5, individual[0]))
    if random.random() < mutation_rate:
        individual[1] += random.uniform(-1, 1)
        individual[1] = max(-5, min(5, individual[1]))
    return individual

def execute_ag(visualize=False):
    population = [create_individual() for _ in range(size_population)]
    evaluations = [fitness_function(ind) for ind in population]
    # best_individual = population[evaluations.index(min(evaluations))]
    best_fitness = min(evaluations)
    number_generations = 0
    terminal = 0
    
    if visualize:
        print("\n--- INICIANDO NOVA EXECUÇÃO ---")

    while number_generations < max_generations:
        new_population = []
        for _ in range(size_population):
            parent1 = selection(population, evaluations)
            parent2 = selection(population, evaluations)
            child = crossover(parent1, parent2)
            child = mutation(child)
            new_population.append(child)

        population = new_population
        evaluations = [fitness_function(ind) for ind in population]

        # current_best_individual = population[evaluations.index(min(evaluations))]
        current_best_fitness = min(evaluations)

        if current_best_fitness < best_fitness:
            # best_individual = current_best_individual
            best_fitness = current_best_fitness
            terminal = 0
        else:
            terminal += 1
            if terminal >= 20:
                if visualize:
                    print(f"\nConvergência atingida após {number_generations} gerações.")
                break

        if visualize:
            print(f"Geração {number_generations}: Melhor fitness = {best_fitness}")
        number_generations += 1
    return best_fitness, number_generations

SR_final = 0
executions = 100
total_generations_created = 0

print(f"Executando o algoritmo genético {executions} vezes...")

for _ in range(executions):
    best_roll, gens = execute_ag(visualize=False)
    total_generations_created += gens

    diferenca = abs(best_roll - F_OTIMO)
    if diferenca < 0.01:
        SR_final += 1

NFE_medium = NFE_final / executions
SR_medium = (SR_final / executions) * 100
gens_medium = total_generations_created / executions

print(f"Melhor fitness encontrado: {best_roll}")
print(f"Média de avaliações (NFE): {NFE_medium}")
print(f"Taxa de sucesso (SR): {SR_medium:.2f}%")
print(f"Quantidade de gerações geradas: {gens_medium:.2f}")
