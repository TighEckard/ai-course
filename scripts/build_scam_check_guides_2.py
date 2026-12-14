#!/usr/bin/env python3
"""Second batch of 'Is this a scam?' guides. Reuses build_scam_check_guides.py (all existing slugs are skipped) and adds the guides in scam_guides_2_data.py. Run from repo root."""
src=open('scripts/build_scam_check_guides.py').read()
i=src.index("if __name__=='__main__':")
ns={'__name__':'scam2'}
exec(compile(src[:i],'build_scam_check_guides.py','exec'),ns)
exec(compile(open('scripts/scam_guides_2_data.py').read(),'scam_guides_2_data.py','exec'),ns)
exec(compile("if True:\n"+src[i+len("if __name__=='__main__':"):],'tail','exec'),ns)
