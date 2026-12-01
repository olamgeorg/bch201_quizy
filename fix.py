# fix.py - fixes {q: -> {"q": etc
t = open('generate_notes.py', encoding='utf-8').read()
# Only fix the QS list part, not the HTML part
# Replace JS-style keys with Python-style keys
t = t.replace('{q:', '{"q":')
t = t.replace(',topic:', ',"topic":')
t = t.replace(',options:', ',"options":')
t = t.replace(',answer:', ',"answer":')
t = t.replace(',exp:', ',"exp":')
open('generate_notes.py','w', encoding='utf-8').write(t)
print("FIXED")
