import matplotlib.pyplot as plt
import numpy as np

##################################################
#          Deriva y Selección Natural            #
##################################################

# Valores de los parámetros
fitness_AA = 1.0
fitness_Aa = 0.95
fitness_aa = 0.9
tamano_efectivo = 100
repeticiones = 10

# Condiciones iniciales
p_inicial = 0.5

# Duración de la simulación
duracion = 120


# Definición de la función deriva_sn
def deriva_sn(w_AA, w_Aa, w_aa, p0, n_pop, generaciones, rng):
  p = np.zeros(generaciones + 1)
  p[0] = p0

  for t in range(generaciones):
    # Se simula el efecto de la deriva (muestreo de 2*N alelos)
    aleatorios = rng.random(2 * n_pop)
    A = np.sum(aleatorios <= p[t])
    p_deriva = A / (2 * n_pop)

    # Se simula el efecto de la selección sobre el resultado de la deriva
    q_deriva = 1.0 - p_deriva
    w_barra = (
        p_deriva**2 * w_AA
        + 2.0 * p_deriva * q_deriva * w_Aa
        + q_deriva**2 * w_aa
    )
    p_deriva_y_seleccion = (
        p_deriva**2 * w_AA + p_deriva * q_deriva * w_Aa
    ) / w_barra

    p[t + 1] = p_deriva_y_seleccion

  return p


# Configuración de la semilla aleatoria
rng = np.random.default_rng(73)

# Ejecución de la función deriva_sn para el número de repeticiones estipulado
resultados = np.zeros((duracion + 1, repeticiones))

for i in range(repeticiones):
  resultados[:, i] = deriva_sn(
      fitness_AA, fitness_Aa, fitness_aa, p_inicial, tamano_efectivo, duracion, rng
  )

# Gráfico de los resultados
generaciones_eje = np.arange(0, duracion + 1)

plt.figure(figsize=(8, 5))
for i in range(repeticiones):
  plt.plot(
      generaciones_eje,
      resultados[:, i],
      color="blue",
      label="Réplicas" if i == 0 else "",
  )

plt.xlabel("Generaciones")
plt.ylabel("Frecuencia del alelo A")
plt.ylim(0, 1)
plt.title("Modelo de Deriva Genética\ny Selección Natural")
plt.legend(loc="lower right")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Tomado y modificado de: Roughgarden, J. 1998. Primer of ecological theory. Prentice Hall
