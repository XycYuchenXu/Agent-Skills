#!/usr/bin/env python3
"""Remove duplicate discovery entries without removing reference content or tools."""
from pathlib import Path
import os,re,collections
BASE=Path(__file__).resolve().parent.parent
POOL=BASE/'all_skills'
def name(path):
    m=re.search(r'^name:\s*["\']?([^\n"\']+)', path.read_text(), re.M)
    return m[1].strip() if m else None
def normalize():
    # The generated pool does not exist on a fresh checkout.
    if not POOL.exists():
        return set()
    native={name(p) for p in (POOL/'.system').glob('*/SKILL.md')}
    for p in list(POOL.iterdir()):
        md=p/'SKILL.md'
        if p.is_symlink() and md.exists() and name(md) in native:
            p.unlink()
    flat={name(p/'SKILL.md') for p in POOL.iterdir() if not p.name.startswith('.') and (p/'SKILL.md').exists()}
    gstack=POOL/'gstack'
    if gstack.exists():
        for md in gstack.rglob('SKILL.md'):
            if md.parent!=gstack and name(md) in flat:
                dest=md.with_name('SKILL.reference.md')
                if dest.exists() and dest.read_bytes()!=md.read_bytes():
                    raise RuntimeError(f'Reference differs: {dest}; reconcile before normalization')
                md.replace(dest)
    return native
if __name__=='__main__': normalize()
