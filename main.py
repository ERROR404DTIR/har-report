import sys,json
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit
def report(o):
 h=Counter();s=Counter();m=Counter();entries=o.get("log",{}).get("entries",[])
 for e in entries:
  h[urlsplit(e.get("request",{}).get("url","")).netloc]+=1;r=e.get("response",{})
  s[str(r.get("status","?"))]+=1;m[r.get("content",{}).get("mimeType","unknown").split(";")[0]]+=1
 return {"requests":len(entries),"hosts":h.most_common(),"statuses":s.most_common(),"mime":m.most_common()}
if __name__=="__main__":
 try:print(json.dumps(report(json.loads(Path(sys.argv[1]).read_text())),indent=2))
 except Exception as e:print(e);raise SystemExit(2)