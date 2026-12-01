import matplotlib.pyplot as plt
import numpy as np

st=open("Data/40mm.txt", "r")
st=st.read()
st=list(map(int, st.split('\n')))
ln=len(st)
avg=np.mean(st)
x=[]
y=[]
print(avg)
for i in range(0, 2000):
    y.append(float(st[i]))
    x.append(i)


plt.plot(x, y, label='1 file')
plt.show()
print(avg)