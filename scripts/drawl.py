# find sustained voiced, spectrally steady stretches (ờ..., drawn-out vowels)
import numpy as np, subprocess, sys
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(float)
def drawls(p,min_len=0.30,hop=0.02):
    a=load(p); n=int(16000*hop); N=len(a)//n
    fr=a[:N*n].reshape(N,n); rms=np.sqrt((fr**2).mean(1))
    win=np.hanning(640); spec=[]
    for i in range(N):
        s=a[i*n:i*n+640]
        if len(s)<640: s=np.pad(s,(0,640-len(s)))
        spec.append(np.log1p(np.abs(np.fft.rfft(s*win))[:200]))
    spec=np.array(spec); flux=np.r_[0,np.sqrt(((spec[1:]-spec[:-1])**2).mean(1))]
    voiced=rms>np.percentile(rms,40)
    k=5; fl=np.convolve(flux,np.ones(k)/k,'same')
    steady=voiced&(fl<np.percentile(fl[voiced],25))
    out=[];i=0
    while i<N:
        if steady[i]:
            j=i
            while j<N and steady[j]: j+=1
            if (j-i)*hop>=min_len: out.append((round(i*hop,2),round(j*hop,2)))
            i=j
        else: i+=1
    return out
if __name__=="__main__":
    for x in drawls(sys.argv[1]): print(f"{x[0]}-{x[1]}",end=" ")
