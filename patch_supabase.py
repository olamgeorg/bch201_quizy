t = open('generate_notes.py', encoding='utf-8').read()

# 1. Add Supabase CDN + config before </head> equivalent - in html template
t = t.replace(
    "</style></head>",
    """</style>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
const SUPABASE_URL = "https://otldatnfyvonnfizmxce.supabase.co";
const SUPABASE_KEY = "sb_publishable_2APp_m8dzG_D3jByrIZsiA_JJxYQX2F";
const APP_NAME = "bch201_quizy";
const supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_KEY);
</script></head>"""
)

# 2. Add Name input on start screen
t = t.replace(
    '<label>Timer (min) - Timed mode</label>',
    '<label>Your Name</label><input id="username" value="Olamide George" placeholder="e.g. Olamide George"><br><br><label>Timer (min) - Timed mode</label>'
)

# 3. Save to Supabase on finish + show leaderboard
old_finish = "function finish(){clearInterval(timer);"
new_finish = """async function saveResult(score,total,pct,mode,weakStr){
  try{
    const name = (document.getElementById('username')?.value || localStorage.getItem('bch_name') || 'Olamide George').trim() || 'Anonymous';
    localStorage.setItem('bch_name', name);
    const {error} = await supabaseClient.from('app_results').insert([{app_name: APP_NAME, user_name: name, score: score, total: total, pct: pct, mode: mode, weak_topics: weakStr}]);
    if(error) console.log('Supabase save error', error);
  }catch(e){ console.log('Supabase error', e); }
}
async function loadLeaderboard(){
  try{
    const {data} = await supabaseClient.from('app_results').select('*').eq('app_name', APP_NAME).order('pct',{ascending:false}).order('created_at',{ascending:false}).limit(10);
    const el = document.getElementById('leaderboard');
    if(!el) return;
    if(!data || !data.length){ el.innerHTML = 'No scores yet. Be the first!'; return; }
    el.innerHTML = data.map((r,i)=> `<div style="display:flex;justify-content:space-between;padding:8px;border-bottom:1px solid #eee"><span>${i+1}. ${r.user_name}</span><b>${r.score}/${r.total} (${r.pct}%)</b></div>`).join('');
  }catch(e){ console.log(e); }
}
function finish(){clearInterval(timer);"""
if old_finish in t:
    t = t.replace(old_finish, new_finish)
    print("Patched finish")
else:
    print("finish NOT found")

# 4. Call save + leaderboard inside finish - after pct calc
t = t.replace(
    "let pct=Math.round(score/qs.length*100);",
    "let pct=Math.round(score/qs.length*100); let modeNow=document.getElementById('mode').value; let weakForDb=Object.entries(weak).map(([k,v])=>`${k}:${v}`).join(', ')||'none'; saveResult(score,qs.length,pct,modeNow,weakForDb); setTimeout(loadLeaderboard,800);"
)

# 5. Add leaderboard box to result screen
t = t.replace(
    '<button class="primary" onclick="location.reload()">Retake</button>',
    '<div class="card"><h3>🏆 Leaderboard - BCH201 Quizy</h3><div id="leaderboard">Loading...</div></div><button class="primary" onclick="location.reload()">Retake</button>'
)

# 6. Load leaderboard on page load too
t = t.replace(
    "document.getElementById('topic').innerHTML=",
    "setTimeout(loadLeaderboard,500); document.getElementById('topic').innerHTML="
)

open('generate_notes.py','w', encoding='utf-8').write(t)
print("SUPABASE PATCH DONE")
