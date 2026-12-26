import sys,struct,io,zipfile,os
class Dex:
 def __init__(self,data):self.d=data;self.sn,self.so,self.tn,self.to,self.pn,self.po,self.fn,self.fo,self.mn,self.mo,self.cn,self.co=struct.unpack_from('<12I',data,56)
 def uint(self,o):return struct.unpack_from('<I',self.d,o)[0]
 def uleb(self,o):
  x=0;s=0
  while True:
   b=self.d[o];o+=1;x|=(b&127)<<s;s+=7
   if b<128:return x,o
 def string(self,i):
  o=self.uint(self.so+i*4);_,o=self.uleb(o);return self.d[o:self.d.index(b'\0',o)].decode('utf-8','replace')
 def typ(self,i):return self.string(self.uint(self.to+i*4))
 def fields(self):
  for i in range(self.cn):
   off=self.co+32*i; a=struct.unpack_from('<8I',self.d,off)
   if self.typ(a[0])!='Lapp/morphe/extension/BuildConfig;': continue
   data=a[6];count,data=self.uleb(data)
   for _ in range(3):_,data=self.uleb(data)
   names=[];idx=0
   for _ in range(count):
    n,data=self.uleb(data); idx+=n; _,data=self.uleb(data);names.append(self.string(self.uint(self.fo+idx*8+4)))
   vals=a[7];n,vals=self.uleb(vals); out={}
   for name in names[:n]:
    head=self.d[vals];vals+=1;typ=head&31;arg=head>>5
    if typ in [0x1e,0x1f]:continue
    raw=int.from_bytes(self.d[vals:vals+arg+1],'little');vals+=arg+1
    if typ==0x17:out[name]=self.string(raw)
   return out
  raise ValueError('BuildConfig not found')
if __name__=='__main__':
 p=sys.argv[1]; d=zipfile.ZipFile(p).read('extensions/automotive.mpe') if p.endswith('.mpp') else open(p,'rb').read(); vals=Dex(d).fields()
 if len(sys.argv)>2:
  with open(sys.argv[2],'a') as f:
   for k in ('MAPS_CAR_REPORT_URL','MAPS_CAR_REPORT_KEY'):
    v=vals[k]; assert v and '\n' not in v and '\r' not in v
    print('::add-mask::'+v);f.write(k+'='+v+'\n')
 else: print({k:len(v) for k,v in vals.items()})
