import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#    Selección Natural en diploides sexuales     #
#      Para el caso de Fitnesses relativos       #
##################################################


# Supuestos:
#  Organismos diploides
#  Sexuales
#  Un locus (2 alelos)
#  Fitnesses constantes

# Condiciones iniciales:
p = 0.1  # Frecuencia inicial del alelo A
q = 0.9  # Frecuencia inicial del alelo a

# Parámetros:
s_AA = 0.0  # Coeficiente de selección para AA
s_Aa = 0.1  # Coeficiente de selección para Aa
s_aa = 0.2  # Coeficiente de selección para aa

# Aptitudes relativas derivadas de los coeficientes de selección:
w_AA = 1.0 - s_AA
w_Aa = 1.0 - s_Aa
w_aa = 1.0 - s_aa

# Tiempo a simular:
generaciones = 100  # Número de generaciones a simular


# Función para calcular el fitness medio:
def fitness_promedio(p_freq, q_freq):
  return (
      p_freq**2 * w_AA
      + 2 * p_freq * q_freq * w_Aa
      + q_freq**2 * w_aa
  )


# Vectores para almacenar las frecuencias a lo
# largo de las generaciones:
p_valores = np.zeros(generaciones)
q_valores = np.zeros(generaciones)
p_valores[0] = p
q_valores[0] = q

# Simulación a lo largo de las generaciones:
for gen in range(1, generaciones):
  w_barra = fitness_promedio(p, q)
  f_AA = (p**2 * w_AA) / w_barra
  f_Aa = (2 * p * q * w_Aa) / w_barra
  f_aa = (q**2 * w_aa) / w_barra

  p = f_AA + 0.5 * f_Aa
  q = f_aa + 0.5 * f_Aa

  p_valores[gen] = p
  q_valores[gen] = q

# Resultados:
resultados = pd.DataFrame({
    "Generacion": np.arange(1, generaciones + 1),
    "Frecuencia_A": p_valores,
    "Frecuencia_a": q_valores,
})

print(resultados.to_string(index=False))

# Gráfico de las frecuencias alélicas:
plt.figure(figsize=(8, 5))
plt.plot(
    resultados["Generacion"],
    resultados["Frecuencia_A"],
    color="black",
    label="Frecuencia A",
)
plt.plot(
    resultados["Generacion"],
    resultados["Frecuencia_a"],
    color="red",
    label="Frecuencia a",
)

plt.xlabel("Generación")
plt.ylabel("Frecuencia")
plt.ylim(0, 1)
plt.title("Evolución de las Frecuencias Alélicas")
plt.legend(title="Alelo", loc="center right")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ojo: Si se va a correr de nuevo como script o celda, es importante
# asegurarse de dar a "p" y "q" sus valores iniciales.
