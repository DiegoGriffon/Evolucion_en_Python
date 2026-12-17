import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

##################################################
#    Selección Natural en haploides asexuales    #
#               Tiempo Continuo                  #
##################################################


# Supuestos:
# Organismos Asexuales
# Haploides
# Uníparos (Semelparos)
# Dos tipos genéticos
# Tiempo Continuo


# Función que define el modelo:
def modelo(t, y, r1, r2):
  p = y[0]
  dp = p * (r1 - (r1 * p + r2 * (1 - p)))
  return [dp]


# Condiciones iniciales
p0 = 0.01  # Frecuencia inicial del alelo 1

# Parámetros:
r1 = 1.1
r2 = 1.0

# Tiempo a simular:
tiempo_final = 200.0
dt = 0.01
tiempo = np.arange(0.0, tiempo_final + dt, dt)

# Resolver la ecuación diferencial (modelo):
solucion = solve_ivp(
    fun=lambda t, y: modelo(t, y, r1, r2),
    t_span=(tiempo[0], tiempo[-1]),
    y0=[p0],
    t_eval=tiempo,
    method="RK45",
)

# Extraer resultados:
t_vals = solucion.t
p_vals = solucion.y[0]
q_vals = 1.0 - p_vals

# Equivalente a Resultado[1:10,] en R (primeras 10 filas: tiempo, p, q):
primeras_10 = np.column_stack((t_vals[:10], p_vals[:10], q_vals[:10]))
print(primeras_10)

# Graficar los resultados:
plt.plot(t_vals, p_vals, color="black", label="Alelo 1 (p)")
plt.plot(t_vals, q_vals, color="blue", label="Alelo 2 (q)")

plt.xlabel("Tiempo")
plt.ylabel("Frecuencia de los alelos")
plt.ylim(0, 1)
plt.title("Simulación de Selección Natural")
plt.legend(loc="center right")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Ejercicio: cambiar los valores de los parámetros
