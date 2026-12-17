import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#           Ecuación del mejorador               #
#  Avance por selección en varias generaciones   #
#         (Heredabilidad Constante)              #
##################################################


# Parámetros del modelo:
h2 = 0.5  # Heredabilidad en sentido estricto
S = 10.0  # Diferencial de selección

# Condiciones iniciales:
media_inicial = 100.0  # Media inicial del rasgo

# Tiempo a simular:
generaciones = 20  # Número de generaciones

# Vector para almacenar la media del rasgo
# en cada generación:
media_del_fenotipo = np.zeros(generaciones)
media_del_fenotipo[0] = media_inicial

# Calcular la respuesta a la selección en
# cada generación:
for gen in range(1, generaciones):
  R = h2 * S
  media_del_fenotipo[gen] = media_del_fenotipo[gen - 1] + R

# Crear un DataFrame para graficar:
data = pd.DataFrame({
    "Generacion": np.arange(1, generaciones + 1),
    "Media_caracteristica": media_del_fenotipo,
})

# Graficar los resultados:
plt.figure(figsize=(8, 5))
plt.plot(
    data["Generacion"],
    data["Media_caracteristica"],
    color="blue",
    marker="o",
    markerfacecolor="red",
    markeredgecolor="red",
)

plt.xlabel("Generación")
plt.ylabel("Media del Rasgo")
plt.title("Avance por Selección\n(Varias Generaciones)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

##############################################

# Aumento en la media del fenotipo
# en el ciclo total de selección:
avance_total = media_del_fenotipo[-1] - media_inicial
print("Aumento total en la media del fenotipo:", avance_total)
