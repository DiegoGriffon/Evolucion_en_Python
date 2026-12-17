import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#         Selección Natural y mutación           #
##################################################


# Supuestos:
#  Organismos diploides
#  Un locus (2 alelos)
#  Fitnesses constantes
#  Mutación en sentido del alelo deletéreo

# Parámetros del modelo:
mu = 1e-6  # Tasa de mutación, de "A" hacia "a", irreversible
s = 0.1  # Coeficiente de selección contra el alelo deletéreo ("a")
R_AA = 1.0  # Fitness de AA
R_Aa = 1.0  # Fitness de Aa, "A" es completamente dominante sobre "a"
R_aa = 1.0 - s  # Fitness de aa

# Condición inicial:
q0 = 0.3  # Frecuencia inicial del alelo deletéreo

# Tiempo a simular:
generaciones = 7000  # Número de generaciones


# Función para calcular la frecuencia
# del alelo deletéreo en cada generación:
def balance_mutacion_seleccion(q_val, mu_val, w_AA, w_Aa, w_aa):
  p_val = 1.0 - q_val
  delta_q_m = mu_val * p_val
  w_bar = p_val**2 * w_AA + 2.0 * p_val * q_val * w_Aa + q_val**2 * w_aa
  delta_q_s = (
      p_val
      * q_val
      * (q_val * w_aa - q_val * w_Aa + p_val * w_Aa - p_val * w_AA)
      / w_bar
  )
  q_siguiente = q_val + delta_q_m + delta_q_s
  return q_siguiente


# Simulación:
q = np.zeros(generaciones)
q[0] = q0  # Se asigna el valor de la frecuencia inicial

for gen in range(1, generaciones):
  q[gen] = balance_mutacion_seleccion(q[gen - 1], mu, R_AA, R_Aa, R_aa)

# Graficar los resultados:
resultado = pd.DataFrame(
    {"Generacion": np.arange(1, generaciones + 1), "Frecuencia": q}
)

plt.figure(figsize=(8, 5))
plt.plot(resultado["Generacion"], resultado["Frecuencia"], color="blue")
plt.xlabel("Generación")
plt.ylabel("Frecuencia del Alelo Deleterio")
plt.title("Equilibrio Mutación-Selección")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

###### Frecuencia final ######

# Predicción teórica:
print("Predicción teórica (sqrt(mu/s)):", round(np.sqrt(mu / s), 4))

# Frecuencia al final de la simulación:
print("Frecuencia al final de la simulación:", round(q[-1], 4))
