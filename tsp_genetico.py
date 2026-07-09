import random
import numpy as np

POBLACION = 100
GENERACIONES = 50
TASA_MUTACION = 0.01
CIUDADES = 20


def generar_distancias(n_ciudades):
    """Genera una matriz simétrica de distancias aleatorias entre ciudades."""
    coords = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n_ciudades)]
    distancias = np.zeros((n_ciudades, n_ciudades))
    for i in range(n_ciudades):
        for j in range(n_ciudades):
            if i != j:
                dx = coords[i][0] - coords[j][0]
                dy = coords[i][1] - coords[j][1]
                distancias[i][j] = (dx ** 2 + dy ** 2) ** 0.5
    return distancias


def fitness(ruta, distancias):
    total = sum(distancias[ruta[i]][ruta[i + 1]]
                for i in range(len(ruta) - 1))
    return 1 / total


def seleccionar(poblacion, fitnesses):
    participantes = random.sample(
        list(zip(poblacion, fitnesses)), 5)
    return max(participantes,
               key=lambda x: x[1])[0]


def cruzar(p1, p2):
    punto = random.randint(1, len(p1) - 2)
    hijo = p1[:punto]
    hijo += [g for g in p2 if g not in hijo]
    return hijo


def mutar(ruta, tasa):
    if random.random() < tasa:
        i, j = random.sample(range(len(ruta)), 2)
        ruta[i], ruta[j] = ruta[j], ruta[i]
    return ruta


def poblacion_inicial(n_individuos, n_ciudades):
    base = list(range(n_ciudades))
    poblacion = []
    for _ in range(n_individuos):
        ruta = base[:]
        random.shuffle(ruta)
        poblacion.append(ruta)
    return poblacion


def algoritmo_genetico(distancias):
    poblacion = poblacion_inicial(POBLACION, CIUDADES)

    mejor_ruta = None
    mejor_fitness = -1

    for gen in range(GENERACIONES):
        fitnesses = [fitness(ruta, distancias) for ruta in poblacion]

        # Guardar el mejor de la generación actual
        idx_mejor = fitnesses.index(max(fitnesses))
        if fitnesses[idx_mejor] > mejor_fitness:
            mejor_fitness = fitnesses[idx_mejor]
            mejor_ruta = poblacion[idx_mejor][:]

        nueva_poblacion = []
        for _ in range(POBLACION):
            padre1 = seleccionar(poblacion, fitnesses)
            padre2 = seleccionar(poblacion, fitnesses)
            hijo = cruzar(padre1, padre2)
            hijo = mutar(hijo, TASA_MUTACION)
            nueva_poblacion.append(hijo)

        poblacion = nueva_poblacion

        distancia_mejor = 1 / mejor_fitness
        print(f"Generación {gen + 1}/{GENERACIONES} - "
              f"Mejor distancia: {distancia_mejor:.2f}")

    return mejor_ruta, 1 / mejor_fitness


if __name__ == "__main__":
    random.seed(42)  # opcional, para resultados reproducibles
    distancias = generar_distancias(CIUDADES)
    ruta, distancia = algoritmo_genetico(distancias)
    print("\nMejor ruta encontrada:", ruta)
    print(f"Distancia total: {distancia:.2f}")
    