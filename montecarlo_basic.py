import numpy as np
import matplotlib.pyplot as plt

capital_inicial = 1000
rentabilidad_media = 0.07
volatilidad = 0.15
años = 10
simulaciones = 1000

resultados_finales = []

for i in range(simulaciones):
    capital = capital_inicial
    
    for año in range(años):
        rendimiento_aleatorio = np.random.normal(rentabilidad_media, volatilidad)
        capital = capital * (1 + rendimiento_aleatorio)
    
    resultados_finales.append(capital)

print("Valor medio final:", round(np.mean(resultados_finales), 2))
print("Peor 5% de casos:", round(np.percentile(resultados_finales, 5), 2))
print("Mejor 5% de casos:", round(np.percentile(resultados_finales, 95), 2))

plt.hist(resultados_finales, bins=50)
plt.xlabel("Capital final")
plt.ylabel("Frecuencia")
plt.title("Simulación Monte Carlo de una inversión")
plt.show()