import json,lzma,struct,sys
from pathlib import Path
b=Path(sys.argv[1]).read_bytes()
header=88*128*4+5*88*20
h,m=b[:header],b[header:]
assert len(m)==125664*24
out={}
for stride in (4,24):
    shuffled=b''.join(m[i::stride] for i in range(stride))
    c=lzma.compress(h+shuffled,preset=9)
    raw=lzma.decompress(c)
    restored=bytearray(len(m))
    for i in range(stride):
        restored[i::stride]=raw[header+i*(len(m)//stride):header+(i+1)*(len(m)//stride)]
    assert raw[:header]+restored==b
    out[str(stride)]=len(c)
print(json.dumps({"byte_shuffle_lzma":out,"unique_mode_records":len(set(m[i:i+24] for i in range(0,len(m),24))),"total_modes":len(m)//24},indent=2))
