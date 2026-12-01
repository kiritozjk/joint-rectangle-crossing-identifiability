from itertools import product
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
def grid(b):
    g=np.zeros((16,13),dtype=int)
    for i,w in enumerate(w for w in product(range(2),repeat=3) if sum(w)%2==0):
        r=4*i+1;g[r,:]=1
        for j in range(3):
            c=4*j+1;u=int(b[j]==w[j]);g[r,c:c+2]=[u,1-u];g[r+1,c:c+2]=[1-u,u];g[r-1,c:c+3]=1
    return g
fig,axs=plt.subplots(2,4,figsize=(7.4,4.4))
for par in range(2):
    for ax,b in zip(axs[par],[b for b in product(range(2),repeat=3) if sum(b)%2==par]):
        ax.imshow(grid(b),cmap=ListedColormap(['#e4ecf5','#394d58']),vmin=0,vmax=1,interpolation='nearest')
        ax.set_title(''.join(map(str,b)),fontsize=10);ax.set_xticks([]);ax.set_yticks([])
        for sp in ax.spines.values():sp.set_visible(False)
fig.text(.015,.75,'A: crossing',rotation=90,va='center',fontsize=10)
fig.text(.015,.27,'B: no crossing',rotation=90,va='center',fontsize=10)
fig.subplots_adjust(left=.075,right=.98,top=.94,bottom=.03,wspace=.15,hspace=.25)
fig.savefig('figure.pdf',bbox_inches='tight')
