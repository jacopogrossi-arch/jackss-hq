import numpy as np, os, sys, shutil
from PIL import Image
S='/tmp/claude-0/-home-user-jackss-hq/9c4faa61-af10-52d2-a94d-62634826a752/scratchpad/'
def L(d,i): return S+d+'/'+str(i).zfill(4)+'.jpg'
def img(p): return np.asarray(Image.open(p).convert('RGB'),dtype=np.float32)
n12,n34,n56,n78=173,245,245,216
# lista frame base: (cartella, indice)
base=[('f12',i) for i in range(n12)]+[('f34',i) for i in range(n34)]+[('f56',i) for i in range(n56)]+[('f78',i) for i in range(n78)]
G56=n12+n34; G78=G56+n56
# transizioni: (indice globale del taglio, direzione, A fuori-taglio, B prima-del-taglio, offset B locale)
# dir: (dx,dy) unità dello spostamento di A; B entra dal lato opposto
T=[
 dict(G=G56,       d=(-1,0), A=lambda g:('f34',g-n12) if g-n12<n34 else ('x1',g-n12-n34), B0=('b0a',0), Bi=lambda g:('f56',g-G56)),
 dict(G=G56+115,   d=(0,-1), A=lambda g:('f56',g-G56) if g<G56+115 else ('x2',g-G56-115), B0=('b0b',0), Bi=lambda g:('f56',g-G56)),
 dict(G=G78,       d=(1,0),  A=lambda g:('f56',g-G56) if g<G78 else ('x4',g-G78), B0=('b0c',0), Bi=lambda g:('f78',g-G78)),
 dict(G=G78+115,   d=(-1,0), A=lambda g:('f78',g-G78) if g<G78+115 else ('x6',g-G78-115), B0=('b0d',0), Bi=lambda g:('f78',g-G78)),
]
W,H=1920,1080
def ease(p): return 4*p**3 if p<.5 else 1-(-2*p+2)**3/2
def blur_axis(a,Lpx,axis):
    Lpx=int(Lpx)
    if Lpx<2: return a
    pad=[(0,0)]*3; pad[axis]=(Lpx//2+1,Lpx//2+1)
    b=np.pad(a,pad,mode='edge'); c=np.cumsum(b,axis=axis,dtype=np.float64)
    sl=lambda s,e:tuple(slice(s,e) if k==axis else slice(None) for k in range(3))
    n=a.shape[axis]
    out=(c[sl(Lpx,Lpx+n)]-c[sl(0,n)])/Lpx
    return out.astype(np.float32)
def shift(a,dx,dy,fill=None):
    o=np.zeros_like(a) if fill is None else np.empty_like(a)
    if fill is not None:o[:]=fill
    xs,xd=(max(dx,0),max(-dx,0)); 
    ys,yd=(max(dy,0),max(-dy,0))
    h=H-abs(dy); w=W-abs(dx)
    if h<=0 or w<=0:return o
    o[ys:ys+h,xs:xs+w]=a[yd:yd+h,xd:xd+w]
    return o
repl={}
HW=6
for t in T:
    G=t['G']; dx,dy=t['d']
    for g in range(G-HW,G+HW):
        p=(g-(G-HW)+0.5)/(2*HW); e=ease(p)
        A=img(L(*t['A'](g))); B=img(L(*(t['B0'] if g<G else t['Bi'](g))))
        D=int(e*(W if dx else H))
        if dx:
            a=shift(A,dx*D,0); bshift=shift(B,dx*(D-W),0); mask=np.zeros((H,W,1),np.float32)
            # B copre la zona entrata
            m=np.zeros((H,W),bool)
            if dx<0: m[:,max(W-D,0):]=True
            else: m[:,:D]=True
        else:
            a=shift(A,0,dy*D); bshift=shift(B,0,dy*(D-H))
            m=np.zeros((H,W),bool)
            if dy<0: m[max(H-D,0):,:]=True
            else: m[:D,:]=True
        comp=np.where(m[...,None],bshift,a)
        # leggero scurimento del lato che esce e bagliore al picco
        comp=comp*(1-0.18*np.sin(np.pi*p)*0)+ 14*np.sin(np.pi*p)
        v=np.sin(np.pi*p)  # velocità ~ picco a metà
        Lpx=int(300*v**1.2)
        comp=blur_axis(comp,Lpx,1 if dx else 0)
        repl[g]=np.clip(comp,0,255).astype(np.uint8)
out=S+'seq'
shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
for g,(d,i) in enumerate(base):
    dst=out+'/'+str(g).zfill(5)+'.jpg'
    if g in repl: Image.fromarray(repl[g]).save(dst,quality=93)
    else: os.symlink(L(d,i),dst)
print('seq',len(base),'sostituiti',len(repl))
