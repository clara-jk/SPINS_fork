import numpy as np
import os
import sys
import matplotlib.pyplot as plt
import time
import spinspy as spy
import matpy as mp

# spy.setpath('')
#x,y = spy.get_grid()
#print(x.shape)
#print(y.shape)


fish1 = spy.reader('fish1', 0, [0,-1], [0,-1], [0,-1])
print(fish1.shape)

x = spy.reader('x', [0,-1], 0, 0)
y = spy.reader('y', 0, [0,-1], 0)
z = spy.reader('z', 0, 0, [0,-1])

plt.figure(1)
t0 = time.process_time()
plt.contour(x,z,fish1[:,fish1.shape[1]//2,:].transpose())
t1 = time.process_time()
print('time to plot: {0:1.2e}'.format(t1-t0))
plt.savefig('test.png', format="png")

plt.figure(2)
plt.pcolor(x,z,fish1[:,fish1.shape[1]//2,:].transpose(),cmap="jet")
plt.savefig('test2.png', format="png")

