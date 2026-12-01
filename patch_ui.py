t = open('generate_notes.py', encoding='utf-8').read()

# 1. Responsive CSS - add media query
t = t.replace(
    ".badge{display:inline-block",
    "@media(max-width:600px){body{padding:8px}h1{font-size:20px!important}.card{padding:12px}button,.opt{font-size:15px;padding:14px}h3{font-size:17px;line-height:1.4}} .badge{display:inline-block"
)

# 2. Add A. B. C. D. labels + Quit button in show()
# Old line: ${opts.map(x=>`<button class="opt" onclick="pick(this,${x.idx})">${x.o}</button>`).join('')}
old = "${opts.map(x=>`<button class=\"opt\" onclick=\"pick(this,${x.idx})\">${x.o}</button>`).join('')}"
new = "${opts.map((x,ii)=>`<button class=\"opt\" onclick=\"pick(this,${x.idx})\"><b>${['A','B','C','D'][ii]}.</b> ${x.o}</button>`).join('')}<button onclick=\"if(confirm('Quit quiz?')) location.reload()\" style=\"width:100%;background:#ff4444;color:#fff;margin-top:10px\">Quit ✕</button>"
if old in t:
    t = t.replace(old, new)
    print("Patched A-D + Quit")
else:
    print("A-D line NOT found - check")
    # fallback: try looser
    import re
    print([l for l in t.splitlines() if 'opts.map' in l][:1])

open('generate_notes.py','w', encoding='utf-8').write(t)
print("PATCH DONE")
