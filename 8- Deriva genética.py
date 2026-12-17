import matplotlib.pyplot as plt
import numpy as np

##################################################
#              Deriva genética                   #
##################################################


# Supuestos:
#  Un locus (2 alelos)
#  No existen diferencias en términos de
#  Fitness entre los alelos A y a

# Generador aleatorio moderno de NumPy (reproducible si fijas una semilla):
rng = np.random.default_rng()


# Función para simular un paso generacional
# en la población:
def deriva_una_generacion(p_actual, n_pop, generador=rng):
  # p_actual: frecuencia del alelo A en la generación actual
  # n_pop: tamaño de la población

  # Muestreo aleatorio con reemplazo de 2N alelos ("A" = 1, "a" = 0):
  # Equivale a sample(c("A", "a"), 2*N, replace = TRUE, prob = c(p, 1-p))
  alelos = generador.choice(
      [1, 0], size=2 * n_pop, replace=True, p=[p_actual, 1.0 - p_actual]
  )

  # Contar el número de alelos A en la
  # siguiente generación:
  a_siguiente_generacion = np.sum(alelos == 1)

  # Calcular la nueva frecuencia de A:
  p_nuevo = a_siguiente_generacion / (2 * n_pop)

  return p_nuevo


# Condiciones iniciales de la simulación:
N = 10  # Tamaño efectivo de la población
p0 = 0.5  # Frecuencia inicial del alelo A

# Tiempo a simular:
generaciones = 100

# Vector para almacenar las frecuencias de A
# en cada generación (de t = 0 hasta t = generaciones):
p = np.zeros(generaciones + 1)
p[0] = p0

# Simulación:
for t in range(1, generaciones + 1):
  p[t] = deriva_una_generacion(p[t - 1], N)

# Visualizar los resultados:
tiempos = np.arange(0, generaciones + 1)

plt.figure(figsize=(8, 5))
plt.plot(tiempos, p, color="black")
plt.xlabel("Generación")
plt.ylabel("Frecuencia del alelo A")
plt.ylim(0, 1)
plt.title("Simulación de Deriva Genética")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ejercicio: correr la simulación para diferentes valores del
# tamaño de la población (N).
