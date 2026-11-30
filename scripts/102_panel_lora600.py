"""B-line LoRA-600 checkpoint progression panel (standard 69_panel_b layout)."""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; S=256; CELL=128
def mask(p): return np.array(Image.open(p).convert('L'))<127
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--n',type=int,default=8); ap.add_argument('--out',default=str(ROOT/'docs/images/jit-b-lora600-panel.png')); args=ap.parse_args()
    d=np.load(ROOT/'../DSH_Model_Pipeline/datasets/real-b-practice/pairs_test.npz',allow_pickle=False); X,Y=d['X'],d['Y']; chars=[str(c) for c in d['chars']]; pos={c:i for i,c in enumerate(chars)}
    roots={'LoRA-050':ROOT/'/tmp/jit-l600-gen/ep050','LoRA-100':ROOT/'/tmp/jit-l600-gen/ep100','LoRA-200':ROOT/'/tmp/jit-l600-gen/ep200','LoRA-300':ROOT/'/tmp/jit-l600-gen/ep300','LoRA-400':ROOT/'/tmp/jit-l600-gen/ep400','LoRA-500':ROOT/'/tmp/jit-l600-gen/ep500','LoRA-600':ROOT/'/tmp/jit-l600-gen/ep600'}
    def p(root,ch):
        # root may be relative /tmp; Path handles
        fs=list(Path(root).glob(f'*/generated/*U+{ord(ch):04X}.png'))
        return fs[0] if fs else None
    pref='中一人大山水日月木心手口'
    sel=[c for c in pref if c in pos and all(p(r,c) for r in roots.values())][:args.n]
    for c in chars:
        if len(sel)>=args.n: break
        if c not in sel and all(p(r,c) for r in roots.values()): sel.append(c)
    if len(sel)<4: raise SystemExit('not enough')
    rows=[('真跡',[Y[pos[c]]>127 for c in sel]),('霞鶩文楷',[X[pos[c]]>127 for c in sel])]
    for name,r in roots.items(): rows.append((name,[mask(p(r,c)) for c in sel]))
    lab_w=150; W=lab_w+len(sel)*CELL; H=len(rows)*CELL+30
    img=Image.new('L',(W,H),0); dr=ImageDraw.Draw(img)
    f=ImageFont.truetype(str(ROOT/'data/base/LXGWWenKai-Regular.ttf'),20); small=ImageFont.truetype(str(ROOT/'data/base/LXGWWenKai-Regular.ttf'),16)
    for r,(name,ims) in enumerate(rows):
        dr.text((6,r*CELL+CELL//2-12),name,font=f,fill=255)
        for c,m in enumerate(ims):
            a=np.array(Image.fromarray((m.astype(np.uint8)*255)).resize((CELL-4,CELL-4),Image.LANCZOS))
            img.paste(Image.fromarray(a),(lab_w+c*CELL+2,r*CELL+2))
    for c,ch in enumerate(sel): dr.text((lab_w+c*CELL+6,H-24),ch,font=small,fill=255)
    Path(args.out).parent.mkdir(parents=True,exist_ok=True); img.save(args.out)
    print('panel ->',args.out,img.size,'chars:',''.join(sel))
if __name__=='__main__': main()
