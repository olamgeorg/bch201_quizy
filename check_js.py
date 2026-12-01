import re, subprocess, pathlib
t = open('generate_notes.py').read()
scripts = re.findall(r'<script.*?>(.*?)</script>', t, re.S)
print('found', len(scripts), 'script blocks')
for i, s in enumerate(scripts):
    p = f'/tmp/test{i}.js'
    open(p, 'w').write(s)
    print(i, 'len=', len(s), 'first 80:', s[:80].replace('\n',' '))
    r = subprocess.run(['node','--check',p], capture_output=True, text=True)
    if r.stdout: print(r.stdout)
    if r.stderr: print('ERROR in block', i, ':', r.stderr[:2000])
    else: print('  -> OK, no syntax error')
