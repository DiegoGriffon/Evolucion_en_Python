import matplotlib.pyplot as plt
import numpy as np

##################################################
#//////// Simulación de Selección Natural ////////
##################################################


# Caso (supuestos):
# Organismos Asexuales
# Haploides
# Uníparos (Semelparos)
# Dos tipos genéticos
# Tiempo Discreto

# Condiciones iniciales:
p0 = 0.01  # Frecuencia inicial del alelo 1
q0 = 1 - p0

# Valores de los parámetros:
R1 = 3.0  # Aptitud del alelo 1
R2 = 2.5

# Generaciones a simular:
num_generaciones = 100

# Vectores para almacenar las frecuencias:
p = np.zeros(num_generaciones)
q = np.zeros(num_generaciones)
p[0] = p0  # Se asigna en la primera entrada del vector el valor de la frecuencia inicial del Alelo 1
q[0] = q0

# Bucle para simular las generaciones:
for t in range(1, num_generaciones):
  p[t] = (R1 * p[t - 1]) / (
      R1 * p[t - 1] + R2 * q[t - 1]
  )  # Modelo para la dinámica de la frecuencia del Alelo 1
  q[t] = 1 - p[t]

# Graficar los resultados:
generaciones = np.arange(1, num_generaciones + 1)

plt.plot(generaciones, p, color="black", label="Alelo 1 (p)")  # Se grafica la frecuencia del alelo 1 (p)
plt.plot(generaciones, q, color="blue", label="Alelo 2 (q)")  # Se grafica la frecuencia del alelo 2 (q)

plt.xlabel("Generación")
plt.ylabel("Frecuencia de los alelos")
plt.ylim(0, 1)
plt.title("Simulación de Selección Natural")
plt.legend(loc="center right")  # Se agrega una leyenda
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ejercicio: cambiar los valores de los parámetros
