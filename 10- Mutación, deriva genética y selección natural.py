import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

################################################################################
#   Modelo de simulación de la evolución de frecuencias alélicas: efectos
#       combinados de mutación, deriva genética y selección natural
################################################################################
# Este programa simula la evolución de la frecuencia de un alelo (A) en una
# población diploide considerando tres procesos evolutivos fundamentales:
#
# 1) Mutación
# 2) Deriva genética
# 3) Selección natural
#
# El orden de los procesos dentro de cada generación es:
#
# Mutación -> Deriva genética -> Selección natural
#
################################################################################


# ==============================================================================
# FUNCIÓN PRINCIPAL
# ==============================================================================

# Esta función simula la evolución de la frecuencia del alelo A a lo largo
# de varias generaciones y permite repetir la simulación varias veces.


def simular(
    wAA, wAa, waa, mu, nu, p0, n_pop, generaciones, repeticiones, rng
):
  # Creamos una matriz para almacenar los resultados de todas las simulaciones
  resultados = np.zeros((generaciones + 1, repeticiones))

  # Bucle que repite la simulación varias veces
  for rep in range(repeticiones):
    # Vector que almacenará la frecuencia del alelo A en cada generación
    p = np.zeros(generaciones + 1)

    # p = frecuencia del alelo A
    # p0 = frecuencia inicial
    p[0] = p0

    # Bucle generacional
    for t in range(generaciones):
      # Frecuencia actual del alelo
      p_actual = p[t]

      # -----------------------------------------------------------------------
      # 1. MUTACIÓN
      # -----------------------------------------------------------------------

      # mu = tasa de mutación de A -> a
      # nu = tasa de mutación de a -> A

      # La nueva frecuencia después de mutación es:
      # p' = p(1-mu) + (1-p)nu

      p_mut = p_actual * (1.0 - mu) + (1.0 - p_actual) * nu

      # -----------------------------------------------------------------------
      # 2. DERIVA GENÉTICA
      # -----------------------------------------------------------------------

      # En una población diploide hay 2N copias del gen
      # por lo tanto usamos una distribución binomial con tamaño 2N

      # Esto corresponde al modelo clásico de Wright-Fisher

      a_siguiente = rng.binomial(n=2 * n_pop, p=p_mut)

      # Convertimos el número de copias del alelo en frecuencia
      p_deriva = a_siguiente / (2 * n_pop)

      # -----------------------------------------------------------------------
      # 3. SELECCIÓN NATURAL
      # -----------------------------------------------------------------------

      # Calculamos el fitness promedio de la población
      # usando las frecuencias genotípicas esperadas bajo apareamiento aleatorio

      w_barra = (
          p_deriva**2 * wAA
          + 2.0 * p_deriva * (1.0 - p_deriva) * wAa
          + (1.0 - p_deriva) ** 2 * waa
      )

      # Calculamos la frecuencia del alelo A después de selección

      p_sel = (
          p_deriva**2 * wAA + p_deriva * (1.0 - p_deriva) * wAa
      ) / w_barra

      # Guardamos la frecuencia final de la generación

      p[t + 1] = p_sel

    # Guardamos los resultados de la repetición
    resultados[:, rep] = p

  # Convertimos los resultados en un DataFrame para facilitar la graficación
  df_plot = pd.DataFrame({
      "Generacion": np.tile(np.arange(0, generaciones + 1), repeticiones),
      "Frecuencia_A": resultados.flatten(order="F"),
      "Repeticion": np.repeat(np.arange(1, repeticiones + 1), generaciones + 1),
  })

  return df_plot


def graficar_escenario(df, titulo):
  plt.figure(figsize=(8, 5))
  for _, grupo in df.groupby("Repeticion"):
    plt.plot(grupo["Generacion"], grupo["Frecuencia_A"], alpha=0.7)

  plt.xlabel("Generación")
  plt.ylabel("Frecuencia del alelo A")
  plt.ylim(0, 1)
  plt.title(titulo)
  plt.grid(True, linestyle="--", alpha=0.4)
  plt.tight_layout()
  plt.show()


# ==============================================================================
# ESCENARIO 1: POBLACIÓN PEQUEÑA (DERIVA GENÉTICA FUERTE)
# ==============================================================================

rng = np.random.default_rng(123)

df_ejemplo = simular(
    wAA=1.0,
    wAa=0.95,
    waa=0.9,
    mu=0.0001,
    nu=0.00001,
    p0=0.5,
    n_pop=20,
    generaciones=150,
    repeticiones=10,
    rng=rng,
)

graficar_escenario(
    df_ejemplo,
    "Población pequeña: la deriva genética domina la dinámica evolutiva",
)


# ==============================================================================
# ESCENARIO 2: POBLACIÓN GRANDE (SELECCIÓN NATURAL DOMINANTE)
# ==============================================================================

rng = np.random.default_rng(123)

df_ejemplo = simular(
    wAA=1.0,
    wAa=0.95,
    waa=0.9,
    mu=0.0001,
    nu=0.00001,
    p0=0.5,
    n_pop=2000,
    generaciones=150,
    repeticiones=10,
    rng=rng,
)

graficar_escenario(
    df_ejemplo,
    "Población grande: la selección natural determina la evolución del alelo",
)


# ==============================================================================
# ESCENARIO 3: EQUILIBRIO MUTACIÓN-SELECCIÓN
# ==============================================================================

rng = np.random.default_rng(123)

df_ejemplo = simular(
    wAA=1.0,
    wAa=0.95,
    waa=0.9,
    mu=0.01,
    nu=0.00001,
    p0=0.5,
    n_pop=2000,
    generaciones=150,
    repeticiones=10,
    rng=rng,
)

graficar_escenario(
    df_ejemplo,
    "Equilibrio mutación-selección: mutación introduce 'a' mientras la"
    " selección favorece 'A'",
)
