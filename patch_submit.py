t = open('generate_notes.py', encoding='utf-8').read()

# Add Finish / Submit button to question card
# Find Quit button and add Submit after it
old = '<button onclick="if(confirm(\'Quit quiz?\')) location.reload()"'
new = '<button onclick="finish()" style="width:100%;background:#000;color:#fff;margin-top:10px;font-weight:bold">✅ Submit / Finish & Save to Supabase</button><button onclick="if(confirm(\'Quit quiz?\')) location.reload()"'

if old in t:
    t = t.replace(old, new)
    print("Submit button added")
else:
    print("Quit button NOT found - searching...")
    for l in t.splitlines():
        if "Quit" in l:
            print(l[:200])

# Also make Next on last question say Finish
t = t.replace(
    "Next",
    "Next ➜"
)

open('generate_notes.py','w', encoding='utf-8').write(t)
print("PATCH DONE")
