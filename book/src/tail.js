{
/* 1. Tô màu code Rust trong <pre><code> (bỏ qua .term, .err, code.plain) */
const KW='as|async|await|break|const|continue|crate|dyn|else|enum|extern|false|fn|for|if|impl|in|let|loop|match|mod|move|mut|pub|ref|return|self|Self|static|struct|super|trait|true|type|unsafe|use|where|while|macro_rules|union';
const RE=new RegExp(String.raw`(\/\/[^\n]*)|(\/\*[\s\S]*?\*\/)|(b?"(?:\\.|[^"\\])*")|(b?'(?:\\.|[^'\\])')|\b(${KW})\b|\b(\d[\d_]*(?:\.\d[\d_]*)?(?:e\d+)?(?:[iuf](?:8|16|32|64|128|size))?|0x[\da-fA-F_]+|0b[01_]+)\b|\b([A-Z][A-Za-z0-9_]*)\b|\b([a-z_][a-z0-9_]*!)`,'g');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
document.querySelectorAll('pre:not(.term):not(.err) > code:not(.plain)').forEach(el=>{
 if(el.children.length)return;
 const s=el.textContent;let out='',last=0;
 s.replace(RE,(m,c1,c2,st,ch,kw,nu,ty,mc,off)=>{out+=esc(s.slice(last,off));const cls=c1||c2?'cm':st||ch?'st':kw?'kw':nu?'nu':ty?'ty':'mc';out+=`<span class="${cls}">${esc(m)}</span>`;last=off+m.length;return m});
 el.innerHTML=out+esc(s.slice(last));
});
/* 2. Mục lục: gập trên màn hình hẹp, đánh dấu chương đang đọc, mở mục con */
const d=document.getElementById('tocd');
const wide=matchMedia('(min-width:1100px)');
const sync=()=>{if(wide.matches)d.open=true};
if(!wide.matches)d.open=false;
wide.addEventListener('change',sync);
d.addEventListener('click',e=>{if(e.target.closest('a')&&!wide.matches)d.open=false});
const links=new Map();
document.querySelectorAll('nav.toc > details > ol > li > a').forEach(a=>links.set(a.getAttribute('href').slice(1),a));
const obs=new IntersectionObserver(es=>{es.forEach(en=>{if(!en.isIntersecting)return;const a=links.get(en.target.id);if(!a)return;links.forEach(x=>{x.classList.remove('on');const s=x.parentElement.querySelector('.sub');if(s)s.hidden=true});a.classList.add('on');const s=a.parentElement.querySelector('.sub');if(s)s.hidden=false;if(wide.matches)a.scrollIntoView({block:'nearest'})})},{rootMargin:'-10% 0px -85% 0px'});
document.querySelectorAll('main > section[id], main > .chapter[id]').forEach(s=>obs.observe(s));
}
