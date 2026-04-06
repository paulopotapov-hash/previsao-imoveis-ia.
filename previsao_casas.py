import pandas as pd
from sklearn.linear_model import LinearRegression

dados = {
    'area': [[40], [60], [80], [100], [120], [150]],
    'preco': [100, 150, 200, 250, 300, 375]
}

modelo = LinearRegression()
modelo.fit(dados['area'], dados['preco'])

previsao = modelo.predict([[200]])

print("\n--- IA A FUNCIONAR ---")
print(f"Preco previsto para 200m2: {previsao[0]:.2f} mil euros")

