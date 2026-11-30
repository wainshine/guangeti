"""B-line visual panel for JiT zero-shot / LoRA vs real/B-GAN.

Follows the layout of scripts/69_panel_b.py (B-line review panel): white glyphs on
black, one row per source, labels on the left, target char at the bottom.
Practice set only; clean629 not used.
"""
from __future__ import annotations
import argparse, importlib.util
from pathlib import Path
import cv2, numpy as np, torch
torch.set_num_threads(1)
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
S=256; CELL=128

def load_gan(path):
    spec=importlib.util.spec_from_file_location('ganlib',ROOT/'scripts/21_train_gan.py')
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    g=m.Generator(); g.load_state_dict(torch.load(path,map_location='cpu')['G']); g.eval(); return g

def jit_mask(path):
    a=np.array(Image.open(path).convert('L'))
    return (a<127)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',default=str(ROOT/'../DSH_Model_Pipeline/datasets/real-b-practice/pairs_test.npz'))
    ap.add_argument('--gan',default=str(ROOT/'work-b/ckpt/b_ep080.pt'))
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--out',default=str(ROOT/'docs/images/jit-b-panel.png'))
    args=ap.parse_args()
    d=np.load(args.data,allow_pickle=False); X,Y=d['X'],d['Y']; chars=[str(c) for c in d['chars']]; pos={c:i for i,c in enumerate(chars)}
    # Prefer common chars, then fill from valid practice test.
    preferred='中一人大山水日月木心手口'
    sel=[]
    for ch in preferred:
        if ch in pos and ord(ch)<0x4E00+20000 and len(sel)<args.n: sel.append(ch)
    valid=[c for c in chars if 0x4E00<=ord(c)<0x4E00+20000]
    for c in valid:
        if c not in sel and len(sel)<args.n: sel.append(c)
    # Require all generated files for zero/lora; skip if missing.
    zroot=Path('/tmp/jit-practice-v2/heun-steps25-cfg2.6-interval0.0-1.0-image200-res256/generated')
    l20=Path('/tmp/jit-lora-b-gen/heun-steps25-cfg2.6-interval0.0-1.0-image194-res256/generated')
    l5=Path('/tmp/jit-lora-b2-gen/heun-steps25-cfg2.6-interval0.0-1.0-image194-res256/generated')
    def p(root,ch): return root/f'0000_U+{ord(ch):04X}.png'
    sel=[c for c in sel if p(zroot,c).exists() and p(l20,c).exists() and p(l5,c).exists()][:args.n]
    if len(sel)<4: raise SystemExit('not enough chars')
    G=load_gan(args.gan)
    def gan_mask(ch):
        i=pos[ch]; a=(X[i].astype(np.float32)/127.5-1.0)[None].repeat(3,0)[None]
        with torch.no_grad(): m=G(torch.from_numpy(a).float()).numpy()[0,0]>-0.30
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4)); m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,k)>0
        # same B guard: fill interior counters
        from shiji_page import repair_counters
        m,_=repair_counters(m,ch); return m
    rows=[
      ('真跡', [Y[pos[c]]>127 for c in sel]),
      ('霞鶩文楷（源）', [X[pos[c]]>127 for c in sel]),
      ('JiT 零樣本', [jit_mask(p(zroot,c)) for c in sel]),
      ('JiT LoRA-5ep', [jit_mask(p(l5,c)) for c in sel]),
      ('JiT LoRA-20ep', [jit_mask(p(l20,c)) for c in sel]),
      ('B GAN ep80', [gan_mask(c) for c in sel]),
    ]
    lab_w=150; W=lab_w+len(sel)*CELL; H=len(rows)*CELL+30
    img=Image.new('L',(W,H),0); dr=ImageDraw.Draw(img)
    f=ImageFont.truetype(str(ROOT/'data/base/LXGWWenKai-Regular.ttf'),20)
    small=ImageFont.truetype(str(ROOT/'data/base/LXGWWenKai-Regular.ttf'),16)
    for r,(name,ims) in enumerate(rows):
        dr.text((6,r*CELL+CELL//2-12),name,font=f,fill=255)
        for c,m in enumerate(ims):
            a=np.array(Image.fromarray((m.astype(np.uint8)*255)).resize((CELL-4,CELL-4),Image.LANCZOS))
            img.paste(Image.fromarray(a),(lab_w+c*CELL+2,r*CELL+2))
    for c,ch in enumerate(sel):
        dr.text((lab_w+c*CELL+6,H-24),ch,font=small,fill=255)
    Path(args.out).parent.mkdir(parents=True,exist_ok=True); img.save(args.out)
    print('panel ->',args.out,img.size,'chars:',''.join(sel))
if __name__=='__main__': main()
