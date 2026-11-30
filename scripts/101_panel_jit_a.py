"""A-line visual panel: real vs WenKai vs JiT zero/LoRA-40/LoRA-600.

Uses A-line pairs_multi targets for the chars that also have JiT A outputs.
Same layout as 69_panel_b.py / 100_panel_jit_b.py; visual only.
"""
from __future__ import annotations
import argparse, glob
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; S=256; CELL=128
def mask(p): return np.array(Image.open(p).convert('L'))<127
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--data',default=str(ROOT/'work/pairs_multi.npz')); ap.add_argument('--n',type=int,default=8); ap.add_argument('--out',default=str(ROOT/'docs/images/jit-a-panel.png')); args=ap.parse_args()
    d=np.load(args.data,allow_pickle=True); X,Y=d['X'],d['Y']; chars=[str(c) for c in d['chars']]
    # first occurrence per char
    first={}
    for i,c in enumerate(chars): first.setdefault(c,i)
    roots={'零樣本':ROOT/'data/jit_zeroA','LoRA-40':ROOT/'data/jit_l40A','LoRA-600':ROOT/'data/jit_l600A'}
    def p(root,ch):
        fs=glob.glob(str(root/'*/generated/*U+{:04X}.png'.format(ord(ch))))
        return Path(fs[0]) if fs else None
    pref='中一人大山水日月木心手口天地玄黃'
    sel=[]
    for ch in pref:
        if ch in first and all(p(r,ch) for r in roots.values()) and len(sel)<args.n: sel.append(ch)
    for ch in first:
        if ch not in sel and all(p(r,ch) for r in roots.values()) and len(sel)<args.n: sel.append(ch)
    if len(sel)<4: raise SystemExit('not enough chars: '+repr(sel))
    rows=[('真跡',[Y[first[c]]>127 for c in sel]),('霞鶩文楷（源）',[X[first[c]]>127 for c in sel])]
    for name,r in roots.items(): rows.append((f'JiT {name}',[mask(p(r,c)) for c in sel]))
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
