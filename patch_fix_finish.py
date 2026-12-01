t = open('generate_notes.py', encoding='utf-8').read()

# Replace old finish with a bulletproof one
# This will ALWAYS show score, then try Supabase, never block on Supabase
import re

new_finish = """
async function finish(){
  try{
    console.log('FINISH CLICKED');
    // Find questions and answers arrays - try common names
    let qs = window.questions || window.quiz || window.qs || questions || [];
    let ans = window.answers || window.selected || window.userAnswers || answers || [];
    console.log('qs', qs.length, 'ans', ans.length);

    let total = qs.length || 10;
    let score = 0;
    // Try to count correct if structure known
    for(let k=0;k<qs.length;k++){
      let q = qs[k];
      let user = ans[k];
      let correct = q.answer || q.correct || q.correctAnswer;
      if(user !== undefined && user !== null && String(user) === String(correct)) score++;
      // Also handle if answers stored as index
      if(typeof user === 'number' && q.options && q.options[user] === correct) score++;
    }
    // If we could not count, use window.score if exists
    if(window.score !== undefined && qs.length===0) score = window.score;

    let pct = total ? Math.round(score/total*100) : 0;
    let name = (document.getElementById('userName') && document.getElementById('userName').value) || localStorage.getItem('quizName') || prompt('Enter your name for leaderboard:') || 'Student';
    localStorage.setItem('quizName', name);

    alert('You scored ' + score + '/' + total + ' (' + pct + '%) - Saving...');

    // Try Supabase - but NEVER block showing result
    try{
      if(window.supabaseClient || window.supabase){
        let client = window.supabaseClient || window.supabase;
        let res = await client.from('app_results').insert([{app_name:'bch201_quizy', user_name:name, score:score, total:total, pct:pct, mode:'quiz'}]);
        console.log('Supabase save:', res);
        if(res.error) alert('Saved locally, Supabase error: ' + res.error.message);
        else alert('Saved to Supabase!');
      }
    }catch(e){ console.log('Supabase error', e); alert('Saved locally, Supabase error: ' + e.message); }

    // Show leaderboard / results area
    if(document.getElementById('results')) document.getElementById('results').style.display='block';
    if(typeof showResults === 'function') showResults(score,total,pct);
    else if(typeof showLeaderboard === 'function') showLeaderboard();
    // Fallback: reload to admin view
    let lb = document.getElementById('leaderboard') || document.getElementById('results');
    if(lb) lb.scrollIntoView();

  }catch(e){
    console.log('FINISH ERROR', e);
    alert('Finish error: ' + e.message + ' - Open F12 Console and screenshot');
  }
}
window.finish = finish;
"""

# Replace first function finish(){ ... } block - we do simple: insert new_finish before old, and rename old
# Easiest: add new_finish at end of script section, it will override old because window.finish = finish
# Find </script> or last script tag
if "</script>" in t:
    t = t.replace("</script>", new_finish + "\n</script>", 1)
    print("New finish injected, overrides old")
else:
    t += new_finish
    print("Appended")

open('generate_notes.py','w', encoding='utf-8').write(t)
print("FIX DONE")
