import json,sys
data=json.load(open(sys.argv[1]))
t=open('template.html').read()
open(sys.argv[2],'w').write(t.replace('/*DATA*/[]',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
