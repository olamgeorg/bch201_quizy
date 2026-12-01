t = open('generate_notes.py').read()
old = "function finish(){"
new = "function finish(){ console.log('FINISH CLICKED'); alert('FINISH CLICKED');"
if old in t:
    t = t.replace(old, new, 1)
    open('generate_notes.py','w').write(t)
    print("added log")
else:
    print("finish() not found - check spelling")
