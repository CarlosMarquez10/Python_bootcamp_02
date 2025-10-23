# drear un grafico de barras simple usando matplotlib
import matplotlib.pyplot as plt
# import numpy as np


# cotizaciones = {'ACCIONA': [94.4, 96.75, 84962, 8166.11],
#  'ACERINOX': [8468.0, 8672.0, 88599, 7633.81],
#  'ACS': [37.22, 37.66, 655982, 24517.29],
#  'AENA': [166.1, 167.5, 133738, 22336.1],
#  'AMADEUS': [69.56, 70.64, 640476, 44795.47],
#  'ARCELORMIT.': [14.08, 14318.0, 702841, 9989.65],
#  'BA.SABADELL': [1.0165, 1033.0, 12358512, 12637.65],
#  'BA.SANTANDER': [4.01, 4.0675, 36129692, 145765.44],
#  'BANKIA': [2224.0, 2262.0, 3024454, 6803.54],
#  'BANKINTER': [6522.0, 6604.0, 1375976, 9030.2],
#  'BBVA': [4969.0, 5.05, 26447612, 132560.15],
#  'CAIXABANK': [2762.0, 2806.0, 13031097, 36239.22],
#  'CELLNEX': [30.17, 30.7, 857237, 25965.29],
#  'CIE AUTOMOT.': [23.4, 23.74, 99506, 2343.09],
#  'ENAGAS': [25.07, 25.66, 84254, 21524.77],
#  'ENCE': [3846.0, 3974.0, 2099698, 8219.83],
#  'ENDESA': [22.62, 23.03, 1236799, 28233.46],
#  'FERROVIAL': [21.38, 21.72, 2065931, 44656.05],
#  'GRIFOLS CL.A': [23.27, 23.6, 719503, 16787.55],
#  'IAG': [5292.0, 5.46, 2155081, 11561.95],
#  'IBERDROLA': [8262.0, 8.45, 15637958, 131426.05],
#  'INDITEX': [24.87, 25.19, 2600144, 65012.92],
#  'INDRA A': [9535.0, 9685.0, 39206, 3755.57],
#  'INM.COLONIAL': [9745.0, 9915.0, 671753, 6640.38],
#  'MAPFRE': [2.62, 2654.0, 3045972, 8063.13],
#  'MEDIASET': [6446.0, 6592.0, 2647557, 17277.04],
#  'MELIA HOTELS': [8.02, 8.19, 48021, 3914.93],
#  'MERLIN': [11.83, 12.08, 777543, 9357.77],
#  'NATURGY': [26.53, 26.77, 2100737, 55986.54],
#  'R.E.C.': [19675.0, 19875.0, 1246171, 24585.33],
#  'REPSOL': [14.46, 14605.0, 5046648, 73333.78],
#  'SIEMENS GAME': [14155.0, 14.39, 1054847, 15084.56],
#  'TEC.REUNIDAS': [22.78, 23.2, 1221, 2807.19],
#  'TELEFONICA': [7185.0, 7256.0, 9913249, 71564.99],
#  'VISCOFAN': [48.46, 49.12, 6771, 3295.43]}

# encabezados = ['Final', 'Máximo', 'Minimo', 'Volumen', 'Efectivo'] 

# datos de ejemplo
etiquetas = ['Final', 'Máximo', 'Minimo', 'Volumen', 'Efectivo'] 
tamaños = [95.94, 94.4, 96.75, 84962, 8166.11]
# title = 'ACCIONA'
# crear el grafico de pastel
plt.pie(tamaños, labels=etiquetas, autopct='%1.1f%%', startangle=140)
# agregar titulo
plt.title('ACCIONA')
# mostrar el grafico
plt.show()

# datos de ejemplo
categorias = ['Final', 'Máximo', 'Minimo', 'Volumen', 'Efectivo'] 
valores = [95.94, 94.4, 96.75, 84962, 8166.11]
# crear el grafico de barras
plt.bar(categorias, valores, color='blue')
# agregar titulo y etiquetas
plt.title('ACCIONA')
plt.xlabel('Categorias')
plt.ylabel('Valores')
# mostrar el grafico
plt.show()