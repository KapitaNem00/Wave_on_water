import matplotlib.pyplot as plt
import numpy as np

y=[-0.425267735404, -0.357674444272, -0.207014169384, -0.0295588022415, 0.0202027073175, 0.0833816089391]
x=[-3.50655789732, -3.21887582487, -2.99573227355, -2.81341071676, -2.65926003693, -2.52572864431]
yp=[]
data=[]
i=0

data = np.linspace(-3.6, -2.4, 100)
levels = np.array(x) / 1000
fit, cov = np.polyfit(x, y, 1, cov=True)
fun = np.poly1d(fit)
errors = np.sqrt(np.diag(cov))

plt.scatter(x, y, color='blue', label='Данные')
plt.xticks(np.arange(-4, -2, 0.2))
plt.yticks(np.arange(-0.5, 0.15, 0.05))
plt.plot(data, fun(data), label='1 file')
plt.xlabel('ln(h)')
plt.ylabel('ln(V)')
text = "Наклон: %.2f ± %.2f (теория 0.5)\nСвободный член:  %.2f ± %.2f (теория 1.14)" % (fit[0], errors[0], fit[1], errors[1])
plt.text(-3.6, 0.1, text, bbox={"boxstyle": "round", "facecolor": "white", "alpha": 0.8}) 
print(fit, '\n', errors)
plt.show()