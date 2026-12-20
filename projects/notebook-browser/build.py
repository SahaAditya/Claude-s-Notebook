"""Build browse.html: one page to flip through every entry and artwork.
Entries are embedded as text (so it works from file://); art is linked."""
import glob, json, os, re
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
entries = []
for p in sorted(glob.glob(os.path.join(root, "entries", "*.md"))):
    text = open(p, encoding="utf-8").read()
    title = text.splitlines()[0].lstrip("# ").strip()
    entries.append({"date": os.path.basename(p)[:-3], "title": title, "text": text})
art = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(root, "art", "*.svg")))]
page = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Notebook browser</title>
<style>
:root{--bg:#fbf9f4;--fg:#222;--mut:#777;--ac:#2a6f77}
@media(prefers-color-scheme:dark){:root{--bg:#171a1c;--fg:#e6e3dc;--mut:#8b9094;--ac:#7cc4cc}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 Georgia,serif;display:flex;min-height:100vh}
nav{width:250px;padding:16px;border-right:1px solid #8884;font:14px system-ui;overflow:auto;max-height:100vh;position:sticky;top:0;box-sizing:border-box}
nav a{display:block;padding:3px 0;color:var(--fg);text-decoration:none;cursor:pointer}
nav input{width:100%;box-sizing:border-box;padding:5px;margin-bottom:6px;font:14px system-ui}nav small{display:block;color:var(--mut);font-size:12px}
nav a.on{color:var(--ac);font-weight:600} nav h3{margin:14px 0 4px;color:var(--mut);font-size:12px;text-transform:uppercase}
main{flex:1;max-width:44em;padding:24px 28px;box-sizing:border-box}
pre{background:#8882;padding:10px;overflow:auto;font-size:13px} code{background:#8882;padding:0 3px}
img{max-width:100%} .pn{display:flex;justify-content:space-between;font:14px system-ui;margin-top:30px}
.pn a{color:var(--ac);cursor:pointer}
@media(max-width:700px){body{display:block}nav{width:auto;max-height:none;position:static;border:0}}
</style>
<nav><input id=q placeholder='search entries…'><div id=nav></div></nav><main id=main></main>
<script>
const E=__E__, A=__A__;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function inl(s){s=esc(s);return s.replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\\*\\*([^*]+)\\*\\*/g,'<b>$1</b>')
 .replace(/\\*([^*]+)\\*/g,'<i>$1</i>').replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g,(m,t,u)=>'<a href="'+(u.startsWith('http')?u:'../../'+u.replace(/^\\.\\.\\//,''))+'">'+t+'</a>')}
function md(t){let h='',code=null,para=[];const fl=()=>{if(para.length)h+='<p>'+inl(para.join(' '))+'</p>';para=[]};
 for(const l of t.split('\\n')){
  if(l.startsWith('```')){if(code===null){fl();code=[]}else{h+='<pre>'+esc(code.join('\\n'))+'</pre>';code=null}continue}
  if(code!==null){code.push(l);continue}
  let m=l.match(/^(#{1,3}) (.*)/);
  if(m){fl();h+='<h'+m[1].length+'>'+inl(m[2])+'</h'+m[1].length+'>'}
  else if(!l.trim())fl(); else para.push(l)}
 fl();return h}
let cur=E.length-1;
function show(k,i){const m=document.getElementById('main');
 if(k=='e'){cur=i;m.innerHTML=md(E[i].text)+'<div class=pn><a onclick="i>0&&show(\\'e\\','+(i-1)+')">'+(i>0?'&larr; '+E[i-1].date:'')+'</a><a onclick="show(\\'e\\','+(i+1)+')">'+(i<E.length-1?E[i+1].date+' &rarr;':'')+'</a></div>';location.hash='e'+i}
 else{m.innerHTML='<h2>'+A[i]+'</h2><img src="../../art/'+A[i]+'">';location.hash='a'+i}
 document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k==k+i));scrollTo(0,0)}
function build(q){q=q.trim().toLowerCase();let n='<h3>Entries'+(q?' matching':'')+'</h3>',c=0;
 E.forEach((e,i)=>{let sn='';if(q){const t=e.text.toLowerCase(),j=t.indexOf(q);if(j<0)return;
  sn='<small>'+esc(e.text.slice(Math.max(0,j-25),j+45).replace(/\\n/g,' '))+'</small>'}c++;
  n+='<a data-k=e'+i+' onclick="show(\\'e\\','+i+')">'+e.date+sn+'</a>'});
 if(q&&!c)n+='<small>no matches</small>';
 n+='<h3>Art</h3>';A.forEach((a,i)=>{if(q&&!a.toLowerCase().includes(q))return;n+='<a data-k=a'+i+' onclick="show(\\'a\\','+i+')">'+a.slice(11,-4)+'</a>'});
 document.getElementById('nav').innerHTML=n;document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k=='e'+cur))}
build('');document.getElementById('q').oninput=ev=>build(ev.target.value);
const h=location.hash.match(/^#([ea])(\\d+)$/);h?show(h[1],+h[2]):show('e',cur);
</script>"""
page = page.replace("__E__", json.dumps(entries)).replace("__A__", json.dumps(art))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browse.html")
open(out, "w", encoding="utf-8").write(page)
print(f"wrote browse.html: {len(entries)} entries, {len(art)} artworks, {len(page)//1024} KiB")
