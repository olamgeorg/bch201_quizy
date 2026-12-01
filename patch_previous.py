t = open('generate_notes.py', encoding='utf-8').read()

# 1. Add Previous button next to Submit
# We put it before Submit button
old = '<button onclick="finish()"'
new = '<button onclick="goPrev()" style="width:100%;background:#fff;color:#000;border:2px solid #000;margin-top:10px;font-weight:bold">⬅️ Previous</button><button onclick="finish()"'

if old in t:
    t = t.replace(old, new)
    print("Previous button added")
else:
    print("Submit button not found")
    for l in t.splitlines():
        if "finish()" in l:
            print(l[:250])

# 2. Add goPrev() function - works with common variable names cur / i / idx / qIdx
# We add it before function finish()
t = t.replace(
    "function finish(){",
    """function goPrev(){
  // try to find current question index variable
  if(typeof cur !== 'undefined' && cur > 0){ cur--; show(); return; }
  if(typeof i !== 'undefined' && i > 0){ i--; show(); return; }
  if(typeof idx !== 'undefined' && idx > 0){ idx--; show(); return; }
  if(typeof qIdx !== 'undefined' && qIdx > 0){ qIdx--; show(); return; }
  if(typeof current !== 'undefined' && current > 0){ current--; show(); return; }
  alert('This is the first question');
}
function finish(){"""
)

open('generate_notes.py','w', encoding='utf-8').write(t)
print("PREVIOUS PATCH DONE")
