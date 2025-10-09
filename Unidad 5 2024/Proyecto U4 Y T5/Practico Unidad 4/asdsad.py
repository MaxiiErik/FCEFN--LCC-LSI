import matplotlib.pyplot as plt
import numpy as np

# Definir la sucesión
n = np.arange(1, 10)
a_n = -n

# Crear el gráfico
plt.figure(figsize=(10, 6))
plt.plot(n, a_n, 'o-', label=r'$-n$')
plt.axhline(y=-1, color='g', linestyle='--', label='Cota superior -1')
plt.xlabel('n')
plt.ylabel(r'$-n$')
plt.title(r'Gráfico de la sucesión $\left\{ -n \right\}_{n \in \mathbb{N}}$')
plt.legend()
plt.grid(True)
plt.show()
