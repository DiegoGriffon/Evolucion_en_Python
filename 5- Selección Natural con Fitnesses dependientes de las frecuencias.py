import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#    Selección Natural en diploides sexuales     #
#   Fitnesses dependientes de las frecuencias    #
##################################################


# Supuestos:
#  Organismos diploides
#  Sexuales
#  Un locus (2 alelos)
#  Fitnesses dependientes de las frecuencias

# Condiciones iniciales:
p = 0.6  # Frecuencia inicial del alelo A
q = 0.4  # Frecuencia inicial del alelo a

# Parámetros:
sAA = 1.0  # Coeficiente de selección dependiente de la frecuencia genotipo AA
sAa = 1.0  # Coeficiente de selección dependiente de la frecuencia genotipo Aa
saa = 1.0  # Coeficiente de selección dependiente de la frecuencia genotipo aa

# Tiempo a simular:
generaciones = 50  # Número de generaciones a simular


# Función para calcular el fitness medio:
def fitness_promedio(p_freq, q_freq):
  f_AA = p_freq**2
  f_Aa = 2 * p_freq * q_freq
  f_aa = q_freq**2

  w_AA = 1.0 - sAA * f_AA
  w_Aa = 1.0 - sAa * f_Aa
  w_aa = 1.0 - saa * f_aa

  return f_AA * w_AA + f_Aa * w_Aa + f_aa * w_aa


# Vectores para almacenar las frecuencias
# a lo largo de las generaciones:
p_valores = np.zeros(generaciones)
q_valores = np.zeros(generaciones)
p_valores[0] = p
q_valores[0] = q

# Simulación a lo largo de las generaciones:
for gen in range(1, generaciones):
  f_AA = p**2
  f_Aa = 2 * p * q
  f_aa = q**2

  w_AA = 1.0 - sAA * f_AA
  w_Aa = 1.0 - sAa * f_Aa
  w_aa = 1.0 - saa * f_aa

  w_bar = fitness_promedio(p, q)

  f_AA = (f_AA * w_AA) / w_bar
  f_Aa = (f_Aa * w_Aa) / w_bar
  f_aa = (f_aa * w_aa) / w_bar

  p = f_AA + 0.5 * f_Aa
  q = f_aa + 0.5 * f_Aa

  p_valores[gen] = p
  q_valores[gen] = q

# Resultados:
data = pd.DataFrame({
    "Generacion": np.arange(1, generaciones + 1),
    "Frecuencia_A": p_valores,
    "Frecuencia_a": q_valores,
})

print(data.to_string(index=False))

# Gráfico de las frecuencias alélicas:
plt.figure(figsize=(8, 5))
plt.plot(
    data["Generacion"],
    data["Frecuencia_A"],
    color="black",
    label="Frecuencia A",
)
plt.plot(
    data["Generacion"],
    data["Frecuencia_a"],
    color="red",
    label="Frecuencia a",
)

plt.xlabel("Generación")
plt.ylabel("Frecuencia")
plt.ylim(0, 1)
plt.title(
    "Evolución de las Frecuencias Alélicas\ncon Selección Dependiente de la"
    " Frecuencia"
)
plt.legend(title="Alelo", loc="center right")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ojo: Si se va a correr de nuevo como script o celda, es importante
# asegurarse de dar a "p" y "q" sus valores iniciales.
