import importlib,json,shutil,notes
mods=['fa','fb','fc','fd','fe','ff','fg','fh']+[f'fi{i}' for i in range(1,15)]
for m in mods:importlib.import_module(m)
COPY={'그림305':'그림240','그림238':'그림189','그림274':'그림165','그림284':'그림115'}
for k in ['그림277','그림287','그림290','그림302','그림309','그림312','그림315','그림319']:COPY[k]='그림273'
for d,src in COPY.items():
    shutil.copy(f'simp/{src}.svg',f'simp/{d}.svg')
    if src in notes.N:notes.N[d]=notes.N[src]
json.dump(notes.N,open('notes.json','w'),ensure_ascii=False,indent=1);print(len(notes.N))
