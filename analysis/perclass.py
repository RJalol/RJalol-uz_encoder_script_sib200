import json,glob,sys,collections
import numpy as np
from sklearn.metrics import precision_recall_fscore_support, confusion_matrix
root=sys.argv[1]
out=[]
for f in sorted(glob.glob(root+'/encoder/*/runs.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    for tr in ['latn','cyrl','mixed']:
        rs=[r for r in rows if r['train_cond']==tr]
        if not rs: continue
        names=rs[0]['label_names']; K=len(names)
        for te in ['latn','cyrl']:
            f1s=[];cms=[]
            for r in rs:
                t=r['tests'][te]; y=t['labels']; p=t['preds']
                _,_,f,_=precision_recall_fscore_support(y,p,labels=range(K),zero_division=0)
                f1s.append(f); cms.append(confusion_matrix(y,p,labels=range(K)))
            f1=np.mean(f1s,0); cm=np.sum(cms,0)
            predshare=cm.sum(0)/cm.sum()
            print(rs[0]['model'].split('/')[1],tr,te,'n=%d'%len(rs),
                  'F1/class:',dict(zip(names,np.round(f1,2))),
                  'top predicted class: %s (%.0f%%)'%(names[predshare.argmax()],100*predshare.max()))
