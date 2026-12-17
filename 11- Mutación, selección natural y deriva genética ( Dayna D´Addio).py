import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# =============================================================================
# SIMULACIÓN DE FUERZAS EVOLUTIVAS EN PYTHON
# Mutación + Selección Natural + Deriva Genética
# =============================================================================
# Este programa simula cómo cambia la frecuencia de un alelo (llamado "A")
# en una población a lo largo del tiempo (generaciones), bajo la influencia
# simultánea de tres fuerzas evolutivas:
#   1. MUTACIÓN: cambios espontáneos de un alelo a otro
#   2. SELECCIÓN NATURAL: algunos genotipos sobreviven/se reproducen más
#   3. DERIVA GENÉTICA: cambios aleatorios por tamaño finito de la población
#
# Basado en el script original de Dayna D´Addio.
# =============================================================================


# -----------------------------------------------------------------------------
# PASO 1: DEFINIR LAS FUNCIONES PRINCIPALES
# -----------------------------------------------------------------------------


def aplicar_mutacion(p, mu, nu):
  """Aplica mutación directa (A -> a) y reversa (a -> A)."""
  p_nueva = p * (1.0 - mu) + (1.0 - p) * nu
  return float(np.clip(p_nueva, 0.0, 1.0))


def aplicar_seleccion(p, s, h):
  """Aplica selección natural en un locus diploide con dos alelos (A y a)."""
  q = 1.0 - p

  fitness_AA = 1.0
  fitness_Aa = 1.0 - h * s
  fitness_aa = 1.0 - s

  w_barra = (
      (p**2) * fitness_AA
      + (2.0 * p * q) * fitness_Aa
      + (q**2) * fitness_aa
  )

  if w_barra <= 0.0:
    return p

  numerador = (p**2) * fitness_AA + (p * q) * fitness_Aa
  p_nueva = numerador / w_barra
  return float(np.clip(p_nueva, 0.0, 1.0))


def aplicar_deriva(p, n_pop, rng):
  """Simula deriva genética tipo Wright-Fisher mediante muestreo binomial."""
  k = rng.binomial(n=2 * n_pop, p=p)
  return k / (2 * n_pop)


def simular_una_replica(p0, n_pop, mu, nu, s, h, ngen, rng):
  """Simula una réplica a lo largo de ngen generaciones (incluyendo gen 0)."""
  frecuencias = np.zeros(ngen + 1)
  frecuencias[0] = p0
  p = p0

  for gen in range(ngen):
    p = aplicar_mutacion(p, mu, nu)
    p = aplicar_seleccion(p, s, h)
    p = aplicar_deriva(p, n_pop, rng)
    frecuencias[gen + 1] = p

  return frecuencias


def correr_simulacion(p0, n_pop, mu, nu, s, h, ngen, nrep, rng):
  """Corre nrep réplicas independientes y devuelve un DataFrame largo."""
  filas = []
  generaciones = np.arange(0, ngen + 1)

  for rep in range(1, nrep + 1):
    frecuencias = simular_una_replica(p0, n_pop, mu, nu, s, h, ngen, rng)
    df_rep = pd.DataFrame({
        "generacion": generaciones,
        "frecuencia": frecuencias,
        "replica": rep,
    })
    filas.append(df_rep)

  return pd.concat(filas, ignore_index=True)


# -----------------------------------------------------------------------------
# PASO 2: DEFINIR LOS 4 ESCENARIOS BIOLÓGICOS
# -----------------------------------------------------------------------------

escenario1 = {
    "nombre": (
        "Escenario 1: Deriva Genética Pura\n"
        "(N=20, sin selección, sin mutación)"
    ),
    "p0": 0.5,
    "n_pop": 20,
    "mu": 0.0,
    "nu": 0.0,
    "s": 0.0,
    "h": 0.5,
    "ngen": 200,
    "nrep": 10,
}

escenario2 = {
    "nombre": (
        "Escenario 2: Selección Direccional Fuerte\n"
        "(N=1000, s=0.1, h=0, sin mutación)"
    ),
    "p0": 0.1,
    "n_pop": 1000,
    "mu": 0.0,
    "nu": 0.0,
    "s": 0.10,
    "h": 0.0,
    "ngen": 300,
    "nrep": 10,
}

escenario3 = {
    "nombre": (
        "Escenario 3: Equilibrio Mutación-Selección\n"
        "(N=2000, s=0.1, mu=0.001)"
    ),
    "p0": 0.99,
    "n_pop": 2000,
    "mu": 0.001,
    "nu": 0.0001,
    "s": 0.10,
    "h": 0.0,
    "ngen": 500,
    "nrep": 8,
}

escenario4 = {
    "nombre": (
        "Escenario 4: Todas las Fuerzas Juntas\n"
        "(N=50, s=0.05, mu=0.005, h=0.5)"
    ),
    "p0": 0.5,
    "n_pop": 50,
    "mu": 0.005,
    "nu": 0.002,
    "s": 0.05,
    "h": 0.50,
    "ngen": 400,
    "nrep": 10,
}

todos_los_escenarios = [escenario1, escenario2, escenario3, escenario4]

colores_replicas = [
    "#E63946",
    "#457B9D",
    "#2A9D8F",
    "#E9C46A",
    "#F4A261",
    "#264653",
    "#A8DADC",
    "#6D6875",
    "#B5838D",
    "#52B788",
]


def dibujar_escenario(ax, df_resultados, esc):
  """Dibuja un escenario en un objeto Axes de Matplotlib."""
  for rep, grupo in df_resultados.groupby("replica"):
    color = colores_replicas[(rep - 1) % len(colores_replicas)]
    ax.plot(
        grupo["generacion"],
        grupo["frecuencia"],
        color=color,
        alpha=0.8,
        linewidth=0.9,
        label=f"Réplica {rep}",
    )

  # Líneas de referencia horizontales (p = 0, p = 0.5, p = 1)
  ax.axhline(0.5, linestyle="--", color="gray", linewidth=0.7, alpha=0.8)
  ax.axhline(1.0, linestyle=":", color="black", linewidth=0.7, alpha=0.8)
  ax.axhline(0.0, linestyle=":", color="black", linewidth=0.7, alpha=0.8)

  ax.set_ylim(0.0, 1.0)
  ax.set_yticks(np.arange(0.0, 1.01, 0.2))
  ax.set_title(esc["nombre"], fontsize=10, fontweight="bold", pad=14)
  ax.text(
      0.5,
      1.02,
      f"N={esc['n_pop']}  |  p0={esc['p0']}  |  s={esc['s']}  |  "
      f"h={esc['h']}  |  mu={esc['mu']}  |  nu={esc['nu']}",
      transform=ax.transAxes,
      ha="center",
      va="bottom",
      fontsize=7.5,
      color="dimgray",
  )
  ax.set_xlabel("Generaciones", fontsize=8.5)
  ax.set_ylabel("Frecuencia del alelo A (p)", fontsize=8.5)
  ax.tick_params(axis="both", labelsize=7.5)
  ax.grid(axis="both", linestyle="-", alpha=0.2)
  ax.legend(
      title="Réplica",
      loc="center left",
      bbox_to_anchor=(1.02, 0.5),
      fontsize=7,
      title_fontsize=7.5,
      frameon=False,
  )


# -----------------------------------------------------------------------------
# PASO 3: CORRER SIMULACIONES Y ARMAR PANEL 2x2
# -----------------------------------------------------------------------------

resultados_por_escenario = []

for i, esc in enumerate(todos_los_escenarios, start=1):
  print(f"Corriendo simulación para: {esc['nombre'].replace(chr(10), ' ')}")
  rng = np.random.default_rng(42 + i * 10)
  df_res = correr_simulacion(
      p0=esc["p0"],
      n_pop=esc["n_pop"],
      mu=esc["mu"],
      nu=esc["nu"],
      s=esc["s"],
      h=esc["h"],
      ngen=esc["ngen"],
      nrep=esc["nrep"],
      rng=rng,
  )
  resultados_por_escenario.append((esc, df_res))

print("\nGenerando panel de gráficos 2x2...")
fig, axes = plt.subplots(2, 2, figsize=(13, 9))

for ax, (esc, df_res) in zip(axes.flat, resultados_por_escenario):
  dibujar_escenario(ax, df_res, esc)

plt.tight_layout()
plt.show()

# -----------------------------------------------------------------------------
# PASO 4: GRÁFICOS INDIVIDUALES (OPCIONAL / INTERACTIVO)
# -----------------------------------------------------------------------------
# Si deseas ver cada escenario por separado con pausa entre figuras:
# for i, (esc, df_res) in enumerate(resultados_por_escenario, start=1):
#   fig_ind, ax_ind = plt.subplots(figsize=(8, 5))
#   dibujar_escenario(ax_ind, df_res, esc)
#   plt.tight_layout()
#   plt.show()
#   input(f"Gráfico {i} mostrado. Presiona Enter para continuar...")

print("\n¡Simulación completada exitosamente!")
