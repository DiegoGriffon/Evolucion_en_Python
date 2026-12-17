import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

################################################################################
#   Modelo de Evolución: Mutación, Deriva, Selección y Migración
################################################################################

# ==============================================================================
# FUNCIÓN PRINCIPAL
# ==============================================================================


def simular(
    wAA,
    wAa,
    waa,
    mu,
    nu,
    m,
    pm,
    p0,
    n_pop,
    generaciones,
    repeticiones,
    rng,
):
  # Matriz para almacenar los resultados de todas las repeticiones
  resultados = np.zeros((generaciones + 1, repeticiones))

  for rep in range(repeticiones):
    p = np.zeros(generaciones + 1)
    p[0] = p0

    for t in range(generaciones):
      p_actual = p[t]

      # 1. MUTACIÓN
      # mu = A -> a | nu = a -> A
      p_mut = p_actual * (1.0 - mu) + (1.0 - p_actual) * nu

      # 2. DERIVA GENÉTICA
      # Muestreo aleatorio binomial (Modelo Wright-Fisher)
      a_siguiente = rng.binomial(n=2 * n_pop, p=p_mut)
      p_deriva = a_siguiente / (2 * n_pop)

      # 3. SELECCIÓN NATURAL
      # Fitness promedio de la población
      q_deriva = 1.0 - p_deriva
      w_barra = (
          p_deriva**2 * wAA
          + 2.0 * p_deriva * q_deriva * wAa
          + q_deriva**2 * waa
      )

      # Frecuencia tras la selección (supervivencia diferencial)
      if w_barra == 0.0:
        p_sel = 0.0
      else:
        p_sel = (
            p_deriva**2 * wAA + p_deriva * q_deriva * wAa
        ) / w_barra

      # 4. MIGRACIÓN (Ocurre después de la selección)
      # p_final es el promedio ponderado entre locales e inmigrantes
      p_final = p_sel * (1.0 - m) + pm * m

      # Guardamos el resultado para la siguiente generación
      p[t + 1] = p_final

    resultados[:, rep] = p

  # Convertimos a DataFrame para graficar
  df_plot = pd.DataFrame({
      "Generacion": np.tile(np.arange(0, generaciones + 1), repeticiones),
      "Frecuencia_A": resultados.flatten(order="F"),
      "Repeticion": np.repeat(np.arange(1, repeticiones + 1), generaciones + 1),
  })

  return df_plot


# ==============================================================================
# EJECUCIÓN DEL ESCENARIO: SELECCIÓN VS MIGRACIÓN
# ==============================================================================

rng = np.random.default_rng(123)  # Para reproducibilidad al ejecutar

df_conflicto = simular(
    wAA=1.0,  # Favorece al homocigoto AA
    wAa=0.95,  # Heterocigoto
    waa=0.9,  # Selección en contra del homocigoto aa
    mu=0.0001,  # Tasa mutación A -> a
    nu=0.001,  # Tasa mutación a -> A
    m=0.01,  # 1% de la población son inmigrantes por generación
    pm=0.1,  # Los inmigrantes traen mayoritariamente el alelo "a" (p de A = 0.1)
    p0=0.5,  # Frecuencia inicial
    n_pop=1000,  # Tamaño de la población
    generaciones=200,
    repeticiones=5,
    rng=rng,
)

# ==============================================================================
# VISUALIZACIÓN
# ==============================================================================

plt.figure(figsize=(8, 5))
for _, grupo in df_conflicto.groupby("Repeticion"):
  plt.plot(
      grupo["Generacion"],
      grupo["Frecuencia_A"],
      linewidth=1.5,
  )

plt.ylim(0.0, 1.0)
plt.title(
    "Equilibrio Selección-Migración\nLa selección favorece al alelo 'A'"
    " pero la migración trae alelos 'a'"
)
plt.xlabel("Generación")
plt.ylabel("Frecuencia del alelo A")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
