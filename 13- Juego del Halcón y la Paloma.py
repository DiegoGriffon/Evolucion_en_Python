import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#          Teoría de juegos evolutivos           #
#         Juego del Halcón y la Paloma           #
#          (Agresivos y Colaboradores)           #
##################################################


# Supuestos:
#  Dos tipos genéticos
#  Fitnesses dependientes de las frecuencias


# Parámetros del modelo
V = 6.0  # Valor del recurso
C = 2.0  # Costo de la pelea

# Condiciones iniciales:
frecuencia_inicial_halcones = 0.1  # Frecuencia inicial de halcones

# Tiempo a simular:
generaciones = 10  # Número de generaciones


# Función para calcular el pago esperado (Fitness):
def pagos_esperados(freq_halcones, v_val, c_val):
  pago_halcones = freq_halcones * (v_val - c_val) / 2.0 + (
      1.0 - freq_halcones
  ) * v_val
  pago_palomas = freq_halcones * 0.0 + (1.0 - freq_halcones) * v_val / 2.0
  return pago_halcones, pago_palomas


# Simulación de la dinámica de la población:
def simulacion_juego(p_inicial, v_val, c_val, num_gen):
  freq_halcones = np.zeros(num_gen)
  freq_halcones[0] = p_inicial

  for gen in range(1, num_gen):
    p_actual = freq_halcones[gen - 1]
    pago_h, pago_d = pagos_esperados(p_actual, v_val, c_val)
    pago_promedio = p_actual * pago_h + (1.0 - p_actual) * pago_d
    freq_halcones[gen] = (p_actual * pago_h) / pago_promedio

  return freq_halcones


# Ejecutar la simulación:
frecuencia_halcones = simulacion_juego(
    frecuencia_inicial_halcones, V, C, generaciones
)

# Crear un DataFrame para graficar:
datos = pd.DataFrame({
    "Generacion": np.arange(1, generaciones + 1),
    "Frecuencia_Halcones": frecuencia_halcones,
})

# Graficar los resultados:
plt.figure(figsize=(8, 5))
plt.plot(
    datos["Generacion"],
    datos["Frecuencia_Halcones"],
    color="blue",
)

plt.xlabel("Generación")
plt.ylabel("Frecuencia de Halcones")
plt.ylim(0.0, 1.0)
plt.title("Dinámica del Juego del\nHalcón y la Paloma")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# John Maynard Smith. 1982. Evolution and the Theory
# of Games. Cambridge University Press.

# Deducción de la ecuación dinámica para 
# haploides en tiempo discreto:

# https://n9.cl/ds6qa
