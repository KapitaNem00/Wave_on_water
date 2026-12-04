import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator
fit=[0.15005574, 4.24242423]
fun = np.poly1d(fit)
L=1
tau=0.93
name="80mm"
st=open("Data/"+name+".txt", "r")
st=st.read()
st=list(map(int, st.split('\n')))
ln=len(st)
avg=np.mean(st)
avg2=sum(fun(st[:int((tau-0.2)/15*ln)])) / int((tau-0.2)/15*ln)
x=[]
y=[]
print(avg2)
for i in range(0, ln):
    y.append(float(st[i]))
    x.append(i*15/ln)
plt.grid(color='gray', linestyle='--', linewidth=1) 
plt.plot(x, fun(y), label='1 file')
plt.xticks(np.arange(0, 15, 1))
plt.axvline(tau, color="r", linestyle="--")
plt.axhline(avg2, color="r", linestyle="--")
plt.title("Wave "+name)
plt.xlabel('Время после открытия дверцы')
plt.ylabel('Уровень воды, мм')    
text = "L = %.2f [м]\nt = %.2f [с]\nV = %.2f [м/с]" % (L, tau, L / tau)
plt.text(tau+0.4, avg2-1, text, bbox={"boxstyle": "round", "facecolor": "white", "alpha": 0.8})
plt.savefig('Data/plot/Wave '+name+' full') 
plt.show()
