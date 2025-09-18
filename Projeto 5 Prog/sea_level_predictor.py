import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# 1️⃣ Ler o CSV
df = pd.read_csv("epa-sea-level.csv")

# 2️⃣ Scatter plot
plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Data')

# 3️⃣ Linha de melhor ajuste - todos os anos
slope_all, intercept_all, *_ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
years_all = range(df['Year'].min(), 2051)
line_all = [slope_all * year + intercept_all for year in years_all]
plt.plot(years_all, line_all, color='red', label='Fit: All data')

# 4️⃣ Linha de melhor ajuste - a partir de 2000
df_recent = df[df['Year'] >= 2000]
slope_recent, intercept_recent, *_ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
years_recent = range(2000, 2051)
line_recent = [slope_recent * year + intercept_recent for year in years_recent]
plt.plot(years_recent, line_recent, color='green', label='Fit: 2000+')

# 5️⃣ Personalizar gráfico
plt.xlabel('Year')
plt.ylabel('Sea Level (inches)')
plt.title('Rise in Sea Level')
plt.legend()
plt.grid(True)

# 6️⃣ Salvar gráfico
plt.savefig('sea_level_plot.png')
plt.show()

#O que são cada coisa
#Pontos azuis: dados históricos do nível do mar 
#Linha vermelha: linha de tendência usando todos os anos.
#Linha verde: linha de tendência usando apenas os dados a partir de 2000.
#O eixo X vai até 2050, mostrando a previsão futura.