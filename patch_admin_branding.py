t = open('generate_notes.py', encoding='utf-8').read()

# 1. Branding in header - before <h1>BCH201
t = t.replace(
    "<header><h1>BCH201 QUIZY</h1>",
    """<div style="background:#000;color:#fff;padding:10px 16px;border-radius:12px 12px 0 0;display:flex;justify-content:space-between;align-items:center"><b style="letter-spacing:3px;font-size:20px">CYGNA</b><span style="font-size:12px">CAC RN-7330034</span></div><header><h1>BCH201 QUIZY</h1>"""
)

# 2. Footer copyright + Admin button on home
t = t.replace(
    '<div id="box"></div>',
    """<div id="box"></div>
<div id="adminBox" class="card" style="display:none"><h3>👑 Admin - Olamide George</h3><div id="adminResults">Loading all apps...</div><button onclick="loadAdmin()" style="background:#000;color:#fff;margin-top:10px">Refresh Admin</button></div>
<footer style="text-align:center;color:#555;font-size:13px;margin:16px 0">© 2026 Cygna Company. All rights reserved. | CAC RN-7330034 | A Cygna Product</footer>
<script>
async function loadAdmin(){
  try{
    const {data} = await supabaseClient.from('app_results').select('*').order('created_at',{ascending:false}).limit(100);
    const el = document.getElementById('adminResults');
    if(!data || !data.length){ el.innerHTML='No results yet.'; return; }
    el.innerHTML = data.map(r=> `<div style="display:flex;justify-content:space-between;padding:8px;border-bottom:1px solid #eee;font-size:14px"><span><b>${r.app_name}</b> - ${r.user_name}</span><span>${r.score}/${r.total} (${r.pct}%) - ${r.mode}</span></div>`).join('');
  }catch(e){ console.log(e); }
}
function checkAdmin(){
  const n = (document.getElementById('username')?.value || '').trim().toLowerCase();
  const box = document.getElementById('adminBox');
  if(box && (n==='olamide george' || n==='olamide')){
    box.style.display='block'; loadAdmin();
  } else if(box){ box.style.display='none'; }
}
document.addEventListener('input', checkAdmin);
setTimeout(checkAdmin, 800);
</script>"""
)

# 3. Keep name in localStorage so Admin stays on refresh
t = t.replace(
    "localStorage.setItem('bch_name', name);",
    "localStorage.setItem('bch_name', name); localStorage.setItem('cygna_admin', name);"
)

open('generate_notes.py','w', encoding='utf-8').write(t)
print("BRANDING + ADMIN PATCH DONE")
