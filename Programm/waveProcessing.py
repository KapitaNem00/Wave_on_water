import matplotlib.pyplot as plt
import numpy as np

data = np.linspace(170, 500, 100)
Dpath="Data/Callibration/"
EndName=" mm.txt"
y=[30, 40, 50, 60, 70, 80]
x=[171.07445442875482, 235.69121447028425, 301.212478920742, 381.24448897795594, 454.3842794759825, 485.9418886198547]
yp=[]

def avgM (mm) :
    st=open(Dpath+str(mm)+EndName, "r")
    st=st.read()
    st=list(map(int, st.split('\n')))
    avg=np.mean(st)
    return avg

i=0


fit = np.polyfit(x, y, 1)
fun = np.poly1d(fit)

plt.scatter(x, y, color='blue', label='Данные')
plt.plot(data, fun(data), label='1 file')
plt.title("Калибровочный график")
plt.xlabel('Данные с ацп')
plt.ylabel('Уровень воды, мм')
print(fit)
plt.show()