import numpy as np,os
a=np.loadtxt(os.environ["TEMP"]+"/mv-OC.txt",skiprows=1)
np.savetxt("frames/stride.csv",a[:,[0,1,2,3,7,9,15,21,27]],fmt="%.6f",delimiter=",")
