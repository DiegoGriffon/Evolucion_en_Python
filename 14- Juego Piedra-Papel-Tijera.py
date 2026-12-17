import matplotlib.pyplot as plt
import numpy as np

###########################################################
# Simulación de un juego evolutivo tipo Piedra-Papel-Tijera
###########################################################

# Condiciones iniciales:

# Frecuencias iniciales definidas por usuario:
frecuencias = np.array([0.5, 0.3, 0.2], dtype=float)  # Piedra, Papel, Tijera

# Frecuencias iniciales aleatorias:

# rng = np.random.default_rng(123)  # Para reproducibilidad
# frecuencias = rng.random(3)  # se asigna de forma aleatoria
# las Frecuencias iniciales de las 3 estrategias

frecuencias = frecuencias / np.sum(
    frecuencias
)  # Normalizar para que las
# Frecuencias sumen 1

# Parámetros de la simulación:
generaciones = 1000  # Número de pasos temporales
dt = 0.01  # Tamaño del paso temporal

# Matriz de pagos:
matriz_pagos = np.array(
    [
        [0.0, -1.0, 1.0],  # Piedra vs Piedra, Papel, Tijera
        [1.0, 0.0, -1.0],  # Papel vs Piedra, Papel, Tijera
        [-1.0, 1.0, 0.0],  # Tijera vs Piedra, Papel, Tijera
    ],
    dtype=float,
)

print("Matriz de pagos:")
print(matriz_pagos)


# Función para calcular el fitness de cada estrategia:
def calcular_fitness(freqs, pagos):
  fitness = pagos @ freqs  # Multiplicación matricial (fitness esperado)
  return fitness


# Ecuación de la dinámica:
def dinamica(freqs, fitness):
  fitness_promedio = np.sum(freqs * fitness)  # Aptitud promedio de la población
  d_frecuencias = freqs * (
      fitness - fitness_promedio
  )  # Cambio en Frecuencias
  # (OJO: en tiempo continuo)
  return d_frecuencias


# Matriz para almacenar las Frecuencias a lo largo del tiempo:
resultado = np.full((generaciones, 3), np.nan)
resultado[0, :] = frecuencias

# Simulación:
for t in range(1, generaciones):
  fitness = calcular_fitness(resultado[t - 1, :], matriz_pagos)
  d_frecuencias = dinamica(resultado[t - 1, :], fitness)
  resultado[t, :] = resultado[t - 1, :] + dt * d_frecuencias

  # Asegurar que las Frecuencias permanezcan entre 0 y 1 y sumen 1
  resultado[t, :] = np.maximum(resultado[t, :], 0.0)  # Evitar negativos
  resultado[t, :] = resultado[t, :] / np.sum(resultado[t, :])  # Renormalizar

# Graficar los resultados:
pasos = np.arange(1, generaciones + 1)

plt.figure(figsize=(8, 5))
plt.plot(pasos, resultado[:, 0], color="blue", label="Piedra")
plt.plot(pasos, resultado[:, 1], color="red", label="Papel")
plt.plot(pasos, resultado[:, 2], color="green", label="Tijera")

plt.xlabel("Generaciones")
plt.ylabel("Frecuencias de las estrategias")
plt.ylim(0.0, 1.0)
plt.title("Dinámica evolutiva tipo Piedra-Papel-Tijera")
plt.legend(loc="upper right")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Inspirado en: Alonzo, Suzanne H.; Sinervo, Barry. 2001.
# Mate choice games, context-dependent good genes, and
# genetic cycles in the side-blotched lizard, Uta stansburiana.
# Behavioral Ecology and Sociobiology. 49 (2–3): 176–186.

# Deducción de la ecuación dinámica para
# haploides en tiempo continuo:

# https://n9.cl/5riiv

# Ojo: Ecuación con el punto rojo
