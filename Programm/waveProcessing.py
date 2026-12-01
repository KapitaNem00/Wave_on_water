import matplotlib.pyplot as plt
import numpy as np

data=[]
Dpath="Data/Callibration/"
EndName=" mm.txt"
y=[]
x=[]
yp=[]

def avgM (mm) :
    st=open(Dpath+str(mm)+EndName, "r")
    st=st.read()
    st=list(map(int, st.split('\n')))
    avg=np.mean(st)
    return avg

i=0
while(i<100):
    i=i+20
    x.append(avgM(i))
    y.append(i)


while(i<700):
    i=i+20
    data.append(i)

levels = np.array(x) / 1000
fit = np.polyfit(x, y, 3)
fun = np.poly1d(fit)

plt.scatter(x, y, color='blue', label='Данные')
plt.plot(data, fun(data), label='1 file')
plt.show()