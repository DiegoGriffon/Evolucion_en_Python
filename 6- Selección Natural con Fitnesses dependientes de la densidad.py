import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#    Selección Natural en diploides sexuales     #
#   Fitnesses dependientes de la densidad        #
##################################################


# Supuestos:
#  Organismos diploides
#  Un locus (2 alelos)
#  Fitnesses dependientes de la densidad
#  Densodependencia negativa

# Parámetros del modelo:
K_AA = 10000.0  # Capacidad de carga para el genotipo AA
K_Aa = 9000.0  # Capacidad de carga para el genotipo Aa
K_aa = 8000.0  # Capacidad de carga para el genotipo aa

R_AA = 0.2  # Tasa de crecimiento para el genotipo AA
R_Aa = 0.25  # Tasa de crecimiento para el genotipo Aa
R_aa = 0.3  # Tasa de crecimiento para el genotipo aa

# Tamaño inicial de la población:
N_AA = 1000.0  # Individuos iniciales del genotipo AA
N_Aa = 1000.0  # Individuos iniciales del genotipo Aa
N_aa = 1000.0  # Individuos iniciales del genotipo aa

# Número de generaciones:
generaciones = 300

# Tabla para almacenar resultados:
resultados = pd.DataFrame({
    "generacion": np.arange(1, generaciones + 1),
    "N_total": np.nan,
    "N_AA": np.nan,
    "N_Aa": np.nan,
    "N_aa": np.nan,
})

# Simulación:
for idx in range(generaciones):
  t = idx + 1

  # Calcular el tamaño total de la población:
  N_total = N_AA + N_Aa + N_aa

  # Calcular las tasas de crecimiento ajustadas:
  Lambda_AA = 1.0 + R_AA * (1.0 - N_total / K_AA)
  Lambda_Aa = 1.0 + R_Aa * (1.0 - N_total / K_Aa)
  Lambda_aa = 1.0 + R_aa * (1.0 - N_total / K_Aa)

  # Actualizar el tamaño de la población para cada genotipo:
  N_AA = Lambda_AA * N_AA
  N_Aa = Lambda_Aa * N_Aa
  N_aa = Lambda_aa * N_aa

  # Almacenar los resultados:
  resultados.loc[idx, ["generacion", "N_total", "N_AA", "N_Aa", "N_aa"]] = [
      t,
      N_total,
      N_AA,
      N_Aa,
      N_aa,
  ]

# Graficar resultados:
plt.figure(figsize=(8, 5))
for col in ["N_total", "N_AA", "N_Aa", "N_aa"]:
  plt.plot(resultados["generacion"], resultados[col], label=col)

plt.xlabel("Generación")
plt.ylabel("Número de Individuos")
plt.title(
    "Simulación de Selección Natural\nDependiente de la Densidad"
)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ojo: Si se va a correr de nuevo como script o celda, es importante
# asegurarse de actualizar los tamaños iniciales de las poblaciones.

# Probar diferentes valores de los parámetros hasta encontrar
# algunos que aseguren el polimorfismo de la población.
