import matplotlib.pyplot as plt
import numpy as np

y=[0.653594771242, 0.699300699301, 0.813008130081, 0.970873786408, 1.02040816327, 1.08695652174]
x=[30, 40, 50, 60, 70, 80]
yp=[]
data=[]
i=0

data = np.linspace(0, 100, 100)
y1=np.sqrt(data/1000*14)
levels = np.array(x) / 1000
fit = np.polyfit(x, y, 1)
fun = np.poly1d(fit)

plt.scatter(x, y, color='blue', label='Данные')
plt.plot(data, y1, label='1 file')
plt.xticks(np.arange(0, 110, 20))
plt.yticks(np.arange(0, 1.2, 0.1))
plt.xlabel('Уровень воды, мм')
plt.ylabel('Скорость волны, м/c')    
plt.show()