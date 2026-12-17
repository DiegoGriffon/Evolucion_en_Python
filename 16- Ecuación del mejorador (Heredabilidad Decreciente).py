import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##################################################
#           Ecuación del mejorador               #
#  Avance por selección en varias generaciones   #
#         (Heredabilidad Decreciente)            #
##################################################

# Parámetros del modelo:
S = 10.0  # Diferencial de selección
D = 0.9  # Descuento de la heredabilidad.
# La heredabilidad va a disminuir un 1 - D en cada generación.

# Condiciones iniciales:
h2_inicial = 0.5  # Heredabilidad inicial
media_inicial = 100.0  # Media inicial del rasgo

# Tiempo a simular:
generaciones = 55  # Número de generaciones

# Vector para almacenar la media del rasgo
# en cada generación:
media_del_fenotipo = np.zeros(generaciones)
media_del_fenotipo[0] = media_inicial

# Vector para almacenar la heredabilidad
# en cada generación:
heredabilidad = np.zeros(generaciones)
heredabilidad[0] = h2_inicial

# Calcular la respuesta a la selección
# en cada generación:
for gen in range(1, generaciones):
  # Disminuir la heredabilidad en cada generación
  heredabilidad[gen] = heredabilidad[gen - 1] * D
  # La Heredabilidad disminuye un 1 - D en cada generación

  # Calcular la respuesta a la selección
  R = heredabilidad[gen] * S

  # Actualizar la media del fenotipo
  media_del_fenotipo[gen] = media_del_fenotipo[gen - 1] + R

# Crear un DataFrame para graficar:
data = pd.DataFrame({
    "Generacion": np.arange(1, generaciones + 1),
    "Media_caracteristica": media_del_fenotipo,
    "Heredabilidad": heredabilidad,
})

# Graficar los resultados:
fig, ax1 = plt.subplots(figsize=(8, 5))

# Eje izquierdo: Media del Rasgo (en azul)
(linea_media,) = ax1.plot(
    data["Generacion"],
    data["Media_caracteristica"],
    color="blue",
    marker="o",
    markersize=4,
    label="Media del Rasgo",
)
ax1.set_xlabel("Generación")
ax1.set_ylabel("Media del Rasgo", color="blue")
ax1.tick_params(axis="y", labelcolor="blue")

# Eje derecho secundario: Heredabilidad (en rojo),
# escalada a porcentaje (0 a 100) como en el gráfico original
ax2 = ax1.twinx()
(linea_h2,) = ax2.plot(
    data["Generacion"],
    data["Heredabilidad"] * 100.0,
    color="red",
    marker="o",
    markersize=4,
    label="Heredabilidad (%)",
)
ax2.set_ylabel("Heredabilidad (%)", color="red")
ax2.tick_params(axis="y", labelcolor="red")
ax2.set_ylim(0, 100)

plt.title("Avance por Selección\ncon Disminución de Heredabilidad")
ax1.grid(True, linestyle="--", alpha=0.4)

# Combinar leyendas de ambos ejes sin título de leyenda
lineas = [linea_media, linea_h2]
etiquetas = [linea.get_label() for linea in lineas]
ax1.legend(lineas, etiquetas, loc="center right", frameon=False)

plt.tight_layout()
plt.show()

##################################################
# Aumento en la media del fenotipo
# en el ciclo total de selección:
avance_total = media_del_fenotipo[-1] - media_inicial
print("Aumento total en la media del fenotipo:", avance_total)

# Ejercicio: Probar diferentes valores
# de descuento (D).
