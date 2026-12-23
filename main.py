import os,re
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0];s=open(os.path.join(i,f),'rb').read().strip()
out=[];pos=0
for m in re.finditer(rb'(.)\1+',s,flags=16):
 g=s[pos:m.start()]
 if g:
  b=bytearray(len(g)*2);b[::2]=g;b[1::2]=b'1'*len(g);out.append(bytes(b))
 out.append(m.group(0)[0:1]+str(m.end()-m.start()).encode());pos=m.end()
g=s[pos:]
if g:
 b=bytearray(len(g)*2);b[::2]=g;b[1::2]=b'1'*len(g);out.append(bytes(b))
os.makedirs(o,exist_ok=True);open(os.path.join(o,f[:-3]+'.out'),'wb').write(b''.join(out)+b'\n')
