t = open('generate_notes.py', encoding='utf-8').read()

t = t.replace(
    "Submit / Finish & Save to Supabase",
    "Submit / Finish"
)
t = t.replace(
    "Submit / Finish & Save to SUPABASE",
    "Submit / Finish"
)

open('generate_notes.py','w', encoding='utf-8').write(t)
print("DONE - removed 'to Supabase' text only, button still saves")
