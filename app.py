import json, re
from urllib.parse import parse_qs

RED, BLACK = "K", "S"


class Node:
    def __init__(self, key):
        self.key = key
        self.color = BLACK
        self.left = self.right = self.p = self


NIL = Node(None)


class Tree:
    def __init__(self):
        self.root = NIL
        self.frames = []

    def record(self, title, info):
        def pack(n):
            if n == NIL:
                return None
            return [n.key, n.color, pack(n.left), pack(n.right)]
        self.frames.append([self.index, title, info, pack(self.root)])

    def tree_insert(self, x):
        a, b = self.root, NIL
        while a != NIL:
            b = a
            a = a.left if x.key < a.key else a.right
        x.p = b
        if b == NIL:
            self.root = x
        elif x.key < b.key:
            b.left = x
        else:
            b.right = x
        x.left = x.right = NIL

    def left_rotate(self, a):
        b = a.right
        a.right = b.left
        if b.left != NIL:
            b.left.p = a
        b.p = a.p
        if a.p == NIL:
            self.root = b
        elif a == a.p.left:
            a.p.left = b
        else:
            a.p.right = b
        b.left = a
        a.p = b
        self.log.append(f"SOLA-DÖNME({a.key})")
        case = self.log[-2][-1]
        self.record("Durum " + case + " · " + self.log[-1], f"{b.key} yukarı çıktı. " + ("Sırada Durum 3 var." if case == "2" else "Dönüş tamamlandı."))

    def right_rotate(self, a):
        b = a.left
        a.left = b.right
        if b.right != NIL:
            b.right.p = a
        b.p = a.p
        if a.p == NIL:
            self.root = b
        elif a == a.p.right:
            a.p.right = b
        else:
            a.p.left = b
        b.right = a
        a.p = b
        self.log.append(f"SAĞA-DÖNME({a.key})")
        case = self.log[-2][-1]
        self.record("Durum " + case + " · " + self.log[-1], f"{b.key} yukarı çıktı. " + ("Sırada Durum 3 var." if case == "2" else "Dönüş tamamlandı."))

    def rb_insert(self, x):
        self.log = []
        self.tree_insert(x)
        x.color = RED
        self.record(f"{x.key} eklendi", "Yeni düğüm kırmızı olarak yerleştirildi.")
        while x != self.root and x.p.color == RED:
            if x.p == x.p.p.left:
                y = x.p.p.right
                if y.color == RED:
                    self.log.append("Sol 1")
                    x.p.color = y.color = BLACK
                    x.p.p.color = RED
                    self.record("Durum 1 · Yeniden renklendirme", f"Ebeveyn {x.p.key} ve amca {y.key} siyah, {x.p.p.key} kırmızı oldu. Kontrol yukarı taşınır.")
                    x = x.p.p
                else:
                    if x == x.p.right:
                        self.log.append("Sol 2")
                        x = x.p
                        self.left_rotate(x)
                    self.log.append("Sol 3")
                    x.p.color = BLACK
                    x.p.p.color = RED
                    self.record("Durum 3 · Renk değişimi", f"{x.p.key} siyah, {x.p.p.key} kırmızı oldu. Şimdi büyük ebeveyn üzerinde dönülür.")
                    self.right_rotate(x.p.p)
            else:
                y = x.p.p.left
                if y.color == RED:
                    self.log.append("Sağ 1")
                    x.p.color = y.color = BLACK
                    x.p.p.color = RED
                    self.record("Durum 1 · Yeniden renklendirme", f"Ebeveyn {x.p.key} ve amca {y.key} siyah, {x.p.p.key} kırmızı oldu. Kontrol yukarı taşınır.")
                    x = x.p.p
                else:
                    if x == x.p.left:
                        self.log.append("Sağ 2")
                        x = x.p
                        self.right_rotate(x)
                    self.log.append("Sağ 3")
                    x.p.color = BLACK
                    x.p.p.color = RED
                    self.record("Durum 3 · Renk değişimi", f"{x.p.key} siyah, {x.p.p.key} kırmızı oldu. Şimdi büyük ebeveyn üzerinde dönülür.")
                    self.left_rotate(x.p.p)
        if self.root.color == RED:
            self.root.color = BLACK
            self.record("Kök siyaha boyandı", f"Yeni kök {self.root.key}.")

    def check(self, keys):
        ordered = []

        def visit(x, parent):
            if x == NIL:
                return 1
            assert x.p == parent and x.color in (BLACK, RED)
            if x.color == RED:
                assert x.left.color == x.right.color == BLACK
            left = visit(x.left, x)
            ordered.append(x.key)
            right = visit(x.right, x)
            assert left == right
            return left + int(x.color == BLACK)

        assert self.root.color == NIL.color == BLACK
        visit(self.root, NIL)
        assert ordered == sorted(keys)



def trace(keys):
    tree = Tree()
    for i, key in enumerate(keys):
        tree.index = i
        tree.rb_insert(Node(key))
        tree.check(keys[:i+1])
        tree.frames[-1][2] += " ✓ Kurallar sağlandı."
    return tree.frames


PAGE = r"""<!doctype html><html lang="tr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>RB-INSERT | Ağaç izleyici</title>
<style>
body{background:#f4f5f9;color:#19243a;font:16px system-ui;margin:4vh auto;width:min(94%,1000px)}
small{color:#ab263f;font-weight:700;letter-spacing:2px}h1{margin:5px 0 20px}
section{background:white;border:1px solid #dde2ed;border-radius:18px;padding:20px;margin:14px 0}
form,nav{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
input,button{font:inherit;border-radius:9px;padding:9px 13px;border:1px solid #d6dce7;background:white;color:inherit}
input{min-width:120px;flex:1}button{cursor:pointer}button:hover{border-color:#ae2742}
.primary{background:#19243a;color:white}button:disabled{opacity:.4}
#chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:15px}
#chips button{padding:5px 10px;background:#edf1f7;border:0}#chips .now{background:#ba2344;color:white}
#chips .later{opacity:.55}#graph{overflow:auto}svg{display:block;margin:auto}
h3{margin:0 0 6px}#info{min-height:28px;color:#48566e}#counter{margin-left:auto}
#bar{width:100%;padding:0;margin:15px 0;accent-color:#af2041}footer{font-size:14px;color:#536077}
</style>
<small>RB-INSERT</small><h1>Kırmızı-siyah ağaçlar</h1>
<form id="form"><input aria-label="Ekleme sırası" id="keys" value="7 3 18 10 22 8 11 26 15"><button class="primary">Diziyi çalıştır</button><button type="button" id="demo">Ödev örneği</button></form>
<div id="chips"></div>
<section><div id="graph"></div><h3 id="title"></h3><div id="info"></div>
<input type="range" id="bar" min="0" aria-label="Adım">
<nav><button id="start">Başa dön</button><button id="prev">← Geri</button><button id="next" class="primary">İleri →</button><button id="play">Oynat</button><span id="counter"></span></nav></section>
<form id="append"><input id="newkey" aria-label="Yeni anahtar" placeholder="Yeni tam sayı" required><button>Sona ekle</button></form>
<footer><p>Bir sayıya tıklayarak eklenme anına git. Adımlar için ← ve → tuşlarını kullan. Siyah NIL yaprakları gizlidir.</p></footer>
<script>
const $=id=>document.getElementById(id), demo=$('keys').value;
let frames=[],keys=[],i=0,timer;
function stop(){clearInterval(timer);timer=null;$('play').textContent='Oynat'}
function draw(pos){
 i=Math.max(0,Math.min(frames.length-1,pos));
 const [index,title,info,root]=frames[i];
 $('title').textContent=title;$('info').textContent=info;
 $('bar').max=frames.length-1;$('bar').value=i;
 $('counter').textContent='Adım '+(i+1)+' / '+frames.length;
 $('prev').disabled=i===0;$('next').disabled=i===frames.length-1;
 if(i===frames.length-1)stop();
 [...$('chips').children].forEach((b,j)=>b.className=j===index?'now':j>index?'later':'');
 const w=Math.max($('graph').clientWidth,78*(index+1)),gap=w/(index+1);
 let count=0,depth=0,edges='',nodes='';
 function visit(t,d){
  if(!t)return null;
  const l=visit(t[2],d+1),x=gap*(count+++.5),y=36+d*74,r=visit(t[3],d+1);
  depth=Math.max(depth,d);
  for(const a of [l,r])if(a!==null)edges+='<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+(y+74)+'" stroke="#97a5bb" stroke-width="2"/>';
  nodes+='<g transform="translate('+x+' '+y+')"><circle r="25" fill="'+(t[1]=='K'?'#bd2446':'#141c2b')+'"/><text fill="white" font-weight="600" font-size="'+(String(t[0]).length>3?12:16)+'" text-anchor="middle" y="5">'+t[0]+'</text></g>';
  return x
 }
 visit(root,0);
 $('graph').innerHTML='<svg width="'+w+'" height="'+(90+depth*74)+'">'+edges+nodes+'</svg>';
}
function go(n){stop();draw(n)}
async function run(s,last=false){
 stop();const a=s.trim().split(/[,\s]+/);
 if(a.length>60||a.some(v=>! /^-?\d{1,4}$/.test(v)))return alert('En fazla 60 tam sayı gir. Her sayı en çok dört basamaklı olmalı.');
 try{
 const res=await fetch('/trace?q='+encodeURIComponent(a.join(' ')));
 frames=await res.json();keys=a;
 $('keys').value=a.join(' ');$('chips').replaceChildren();
 a.forEach((v,j)=>{let b=document.createElement('button');b.textContent=v;b.onclick=()=>go(frames.findIndex(f=>f[0]===j));$('chips').append(b)});
 go(last?frames.findIndex(f=>f[0]===a.length-1):0);
 }catch(e){alert('Python programının çalıştığını kontrol et.')}
}
$('form').onsubmit=e=>{e.preventDefault();run($('keys').value)};
$('append').onsubmit=e=>{e.preventDefault();run(keys.join(' ')+' '+$('newkey').value,true);$('newkey').value=''};
$('demo').onclick=()=>run(demo,true);
$('bar').oninput=e=>go(+e.target.value);
$('prev').onclick=()=>go(i-1);$('next').onclick=()=>go(i+1);$('start').onclick=()=>go(0);
$('play').onclick=()=>{if(timer)return stop();if(i===frames.length-1)draw(0);$('play').textContent='Duraklat';timer=setInterval(()=>draw(i+1),1500)};
onkeydown=e=>{if(e.target.tagName!=='INPUT'&&frames.length){if(e.key==='ArrowLeft')go(i-1);if(e.key==='ArrowRight')go(i+1)}};
onresize=()=>{if(frames.length)draw(i)};run(demo,true);
</script></html>"""



def app(environ, start_response):
    path = environ['PATH_INFO']
    status, mime, body = '200 OK', 'text/html', PAGE
    if path == '/trace':
        q = parse_qs(environ.get('QUERY_STRING', '')).get('q', [''])[0].split()
        mime = 'application/json'
        if not 1 <= len(q) <= 60 or not all(re.fullmatch(r'-?[0-9]{1,4}', k) for k in q):
            status, body = '400 Bad Request', '[]'
        else:
            body = json.dumps(trace(list(map(int, q))))
    elif path != '/':
        status, body = '404 Not Found', ''
    data = body.encode()
    start_response(status, [('Content-Type', mime + '; charset=utf-8'), ('Content-Length', str(len(data)))])
    return [data]
