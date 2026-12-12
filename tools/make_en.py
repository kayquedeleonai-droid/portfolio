"""Gera public/index.html (inglês, versão principal) a partir de public/pt/index.html (português).
Rode depois de qualquer mudança na versão em português: python3 tools/make_en.py"""
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PT = os.path.join(ROOT, "public", "pt", "index.html")
EN = os.path.join(ROOT, "public", "index.html")
SITE = "https://portfolio.kayquedeleon.app"
s = open(PT, encoding="utf-8").read()

def rep(a, b, count=0, required=True):
    global s
    if required and a not in s:
        raise SystemExit("Texto não encontrado: " + a[:80])
    s = s.replace(a, b) if not count else s.replace(a, b, count)

# ---------- head ----------
rep('<html lang="pt-BR" class="crt">', '<html lang="en" class="crt">')
s = re.sub(r"<title>.*?</title>", "<title>Kayque Deleon | AI Artist &amp; 3D Artist · Films and commercials made with AI</title>", s, count=1, flags=re.S)
s = re.sub(r'<meta name="description" content="[^"]*">',
  '<meta name="description" content="Kayque Deleon is an AI artist and 3D artist based in São Paulo, Brazil, creating films and commercials with artificial intelligence for Volkswagen, GWM, HBO Max, Philips Avent, Seara, Doriana, Bis and Mãe Terra.">', s, count=1)
rep(f'<link rel="canonical" href="{SITE}/pt/">', f'<link rel="canonical" href="{SITE}/">')
rep('<meta property="og:locale" content="pt_BR">', '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="pt_BR">')
rep(f'<meta property="og:url" content="{SITE}/pt/">', f'<meta property="og:url" content="{SITE}/">')
rep(f'content="{SITE}/og-pt.jpg"', f'content="{SITE}/og.jpg"')
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Kayque Deleon | AI Artist &amp; 3D Artist">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Films and commercials made with artificial intelligence for Volkswagen, GWM, HBO Max, Philips Avent, Seara and other brands.">', s, count=1)
s = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="Kayque Deleon | AI Artist &amp; 3D Artist">', s, count=1)
s = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="Films and commercials made with artificial intelligence for major brands.">', s, count=1)

# JSON-LD
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
g = json.loads(m.group(1))
for n in g["@graph"]:
    t = n.get("@type")
    if t == "ProfilePage":
        n.update({"@id": SITE + "/#page", "url": SITE + "/", "name": "Kayque Deleon | AI Artist & 3D Artist", "inLanguage": "en"})
    elif t == "Person":
        n["jobTitle"] = ["AI Artist", "3D Artist", "Lookdev Artist", "Surfacing Artist", "Character Modeler", "Artista de IA", "Artista 3D"]
        n["description"] = "AI artist and 3D artist based in São Paulo, Brazil. Creates films and commercials with artificial intelligence for major brands, with ten years of experience in 3D as a Lookdev and Surfacing Artist."
        n["knowsAbout"] = ["Generative AI", "AI films", "AI commercials", "AI video", "AI art", "3D", "Lookdev", "Surfacing", "Character modeling", "Art direction", "Advertising"]
        n["nationality"] = {"@type": "Country", "name": "Brazil"}
        n["award"] = ["Clio Awards 2025, Silver (Social Media): Princesses on Periods, Dorival / Bayer"]
    elif t == "WebSite":
        n.update({"name": "Kayque Deleon — AI Artist", "inLanguage": ["pt-BR", "en"]})
    elif t == "ItemList":
        n["name"] = "AI films by Kayque Deleon"
        for li in n["itemListElement"]:
            v = li["item"]; v["inLanguage"] = "en"
            v["name"] = v["name"].replace("— filme com IA", "— AI film")
            v["description"] = re.sub(r"^(.*?) — filme criado com inteligência artificial por Kayque Deleon, artista de IA, para (.*?)\.( Em parceria com The Future Studios\.)?$",
                lambda mm: f"{mm.group(1)} — film created with artificial intelligence by Kayque Deleon, AI artist, for {mm.group(2)}." + (" In partnership with The Future Studios." if mm.group(3) else ""), v["description"])
s = s.replace(m.group(1), json.dumps(g, ensure_ascii=False))

# ---------- body ----------
pairs = [
 ('<a href="#trabalhos" class="pill white">Trabalhos</a>', '<a href="#trabalhos" class="pill white">Work</a>'),
 ('<a href="#sobre" class="pill white">Sobre</a>', '<a href="#sobre" class="pill white">About</a>'),
 ('<a href="#contato" class="pill white">Contato</a>', '<a href="#contato" class="pill white">Contact</a>'),
 ('<a href="/" class="pill lang" hreflang="en" lang="en" aria-label="English version">EN</a>', '<a href="/pt/" class="pill lang" hreflang="pt-BR" lang="pt-BR" aria-label="Versão em português">PT</a>'),
 ('aria-label="Marcas"', 'aria-label="Brands"'),
 ('<p class="role">Artista de IA · Artista 3D</p>', '<p class="role">AI Artist · 3D Artist</p>'),
 ('<h1>Filmes e campanhas criados com IA para grandes marcas.</h1>', '<h1>Films and campaigns made with AI for major brands.</h1>'),
 ('class="btn">Ver trabalhos <span', 'class="btn">View work <span'),
 ('<h2>Trabalhos<br>selecionados</h2>', '<h2>Selected<br>work</h2>'),
 ('</span> filmes para <span id="bcount">', '</span> films for <span id="bcount">'),
 ('</span> marcas.</b> Comerciais, peças digitais e conteúdos de campanha produzidos com inteligência artificial e 3D.', '</span> brands.</b> Commercials, digital pieces and campaign content produced with artificial intelligence and 3D.'),
 ('alt="Kayque Deleon, artista de IA e artista 3D"', 'alt="Kayque Deleon, AI artist and 3D artist"'),
 ('<div class="eyebrow">Sobre</div>', '<div class="eyebrow">About</div>'),
 ('<h2>Artista de IA e artista 3D. Lookdev, surfacing e direção de imagem.</h2>', '<h2>AI artist and 3D artist. Lookdev, surfacing and visual direction.</h2>'),
 ('<p>Sou Kayque Deleon, artista de IA e artista 3D, tenho 29 anos e moro em São Paulo. Trabalho com 3D há dez anos, com especialização em Lookdev e Surfacing: materiais, texturas, luz e o acabamento final de cada plano.</p>',
  "<p>I'm Kayque Deleon, an AI artist and 3D artist, 29, based in São Paulo, Brazil. I've worked in 3D for ten years, specializing in Lookdev and Surfacing: materials, textures, lighting and the final finish of every shot.</p>"),
 ('<p>Nessa função, participei de comerciais em 3D da Honda, de projetos da Turma da Mônica, da animação Abá e Sua Banda e de ',
  '<p>In that role I worked on 3D commercials for Honda, on Turma da Mônica (Monica and Friends) projects, on the animated film Abá e Sua Banda and on '),
 (', campanha de Dorival para a Bayer premiada com Prata no Clio Awards 2025. Como Character Modeler na Mascoteria, modelei personagens para marcas de vários segmentos.</p>',
  ', a campaign by Dorival for Bayer that won Silver at the 2025 Clio Awards. As a Character Modeler at Mascoteria, I modeled characters for brands across many industries.</p>'),
 ('<p>Durante três anos, viajei o mundo enquanto trabalhava com 3D. Esse período ampliou meu repertório visual e cultural e mudou a forma como penso imagem.</p>',
  '<p>For three years I traveled the world while working in 3D. That time broadened my visual and cultural references and changed the way I think about images.</p>'),
 ('<p>Hoje levo essa experiência para filmes e campanhas criados com inteligência artificial, com o mesmo cuidado de luz, textura e direção que aprendi no 3D.</p>',
  '<p>Today I bring that experience to films and campaigns made with artificial intelligence, with the same care for light, texture and direction that I learned in 3D.</p>'),
 ('<span>Mascoteria · personagens para marcas</span>', '<span>Mascoteria · characters for brands</span>'),
 ('<span>Prata · Princesses on Periods (Dorival / Bayer)</span>', '<span>Silver · Princesses on Periods (Dorival / Bayer)</span>'),
 ('<div><b>3 anos</b><span>Viajando o mundo, trabalhando com 3D</span></div>', '<div><b>3 years</b><span>Traveling the world while working in 3D</span></div>'),
 ('<h2>Vamos criar<br>algo <span>juntos?</span></h2>', "<h2>Let's create<br>something <span>together.</span></h2>"),
 ('<label><span>Nome</span><input name="nome" required autocomplete="name" placeholder="Seu nome"></label>', '<label><span>Name</span><input name="nome" required autocomplete="name" placeholder="Your name"></label>'),
 ('<label><span>E-mail</span>', '<label><span>Email</span>'),
 ('placeholder="voce@empresa.com"', 'placeholder="you@company.com"'),
 ('<label><span>Mensagem</span><textarea name="mensagem" rows="5" required placeholder="Conte sobre o projeto, prazo e formato."></textarea></label>',
  '<label><span>Message</span><textarea name="mensagem" rows="5" required placeholder="Tell me about the project, timeline and format."></textarea></label>'),
 ('class="send">Enviar mensagem <span', 'class="send">Send message <span'),
 ('Kayque Deleon · Artista de IA e Artista 3D</span>', 'Kayque Deleon · AI Artist &amp; 3D Artist</span>'),
 ('aria-label="Fechar"', 'aria-label="Close"'), ('aria-label="Anterior"', 'aria-label="Previous"'), ('aria-label="Próximo"', 'aria-label="Next"'),
 # JS content
 ('{ t:"Transformação", f:"volks-transformacao" }', '{ t:"Transformation", f:"volks-transformacao" }'),
 ('{ t:"O Poder de Poer", f:"gwm-poer" }', '{ t:"The Power of Poer", f:"gwm-poer" }'),
 ('{ t:"Filme 01"', '{ t:"Film 01"'), ('{ t:"Filme 02"', '{ t:"Film 02"'), ('{ t:"Filme 03"', '{ t:"Film 03"'),
 ('{ t:"Galeria Seara Gourmet"', '{ t:"Seara Gourmet Gallery"'),
 ('{ t:"Coruja — Hero 30\\""', '{ t:"Owl — Hero 30\\""'),
 ('{ t:"Biscoitos"', '{ t:"Cookies"'),
 ('<span class="partner">Em parceria com <b>', '<span class="partner">In partnership with <b>'),
 ('${b.pieces.length>1?"peças":"peça"}', '${b.pieces.length>1?"pieces":"piece"}'),
 ('alt="${p.t}, filme com IA para ${b.name} por Kayque Deleon"', 'alt="${p.t}, AI film for ${b.name} by Kayque Deleon"'),
 ('`<a class="navl" href="#trabalhos">Trabalhos</a><a class="navl" href="#sobre">Sobre</a><a class="navl" href="#contato">Contato</a>',
  '`<a class="navl" href="#trabalhos">Work</a><a class="navl" href="#sobre">About</a><a class="navl" href="#contato">Contact</a><a class="navl" href="/pt/" hreflang="pt-BR">Português</a>'),
 ('" · em parceria com "', '" · in partnership with "'),
 ('"Preencha nome, um e-mail válido e a mensagem."', '"Please fill in your name, a valid email and a message."'),
 ('"Enviando…"', '"Sending…"'),
 ('_subject:"Novo contato pelo portfólio: "', '_subject:"New portfolio contact (EN): "'),
 ('"Recebido! O formulário está sendo ativado. Tente enviar de novo em alguns minutos."', '"Received! The form is being activated. Please try again in a few minutes."'),
 ('"Mensagem enviada. Obrigado! Respondo em breve."', '"Message sent. Thank you! I\'ll get back to you soon."'),
 ('"Não foi possível enviar agora. Tente de novo ou fale pelo Instagram."', '"Couldn\'t send right now. Please try again or reach me on Instagram."'),
 ('name:"Sobre"}', 'name:"About"}'), ('name:"Contato"}', 'name:"Contact"}'),
]
for a, b in pairs:
    rep(a, b)

# prerendered static blocks: same translations in generated HTML
for a, b in [(">Transformação<", ">Transformation<"), (">O Poder de Poer<", ">The Power of Poer<"), (">Filme 0", ">Film 0"),
             (">Galeria Seara Gourmet<", ">Seara Gourmet Gallery<"), ('>Coruja — Hero 30"<', '>Owl — Hero 30"<'), (">Biscoitos<", ">Cookies<"),
             ("Em parceria com <b>", "In partnership with <b>"), (" peças</span>", " pieces</span>"), (" peça</span>", " piece</span>"),
             (">Trabalhos</a>", ">Work</a>"), (">Sobre</a>", ">About</a>"), (">Contato</a>", ">Contact</a>")]:
    s = s.replace(a, b)
s = re.sub(r'alt="([^"]*?), filme com IA para ([^"]*?) por Kayque Deleon"', lambda mm: f'alt="{mm.group(1)}, AI film for {mm.group(2)} by Kayque Deleon"', s)
for a, b in [("Transformação, AI film", "Transformation, AI film"), ("O Poder de Poer, AI film", "The Power of Poer, AI film"), ("Filme 0", "Film 0"),
             ("Galeria Seara Gourmet, AI", "Seara Gourmet Gallery, AI"), ('Coruja — Hero 30", AI', 'Owl — Hero 30", AI'), ("Biscoitos, AI", "Cookies, AI")]:
    s = s.replace(a, b)

# sugestão de português para quem usa navegador em PT (sem redirecionar, para não atrapalhar o Google)
toast = '''<div class="pt-toast" id="ptToast" lang="pt-BR" hidden><a href="/pt/" hreflang="pt-BR" id="ptGo">Ver em português <span aria-hidden="true">→</span></a><button type="button" aria-label="Fechar" id="ptX">×</button></div>
<script>(function(){try{var t=document.getElementById("ptToast");if(localStorage.getItem("langChoice"))return;if(!/^pt/i.test(navigator.language||""))return;t.hidden=false;
document.getElementById("ptX").onclick=function(){t.hidden=true;localStorage.setItem("langChoice","en");};
document.getElementById("ptGo").onclick=function(){localStorage.setItem("langChoice","pt");};}catch(e){}})();</script>
</body>'''
s = s.replace("</body>", toast, 1)
s = s.replace("/* ---------- Efeitos de TV ---------- */", ".pt-toast{position:fixed;left:50%;top:84px;transform:translateX(-50%);z-index:320;display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 8px 0 18px;white-space:nowrap;border-radius:999px;background:var(--accent);color:#06201d;font-weight:600;font-size:15px;box-shadow:0 10px 30px rgba(0,0,0,.4)}\n.pt-toast[hidden]{display:none}\n@media (max-width:640px){.pt-toast{top:70px;height:40px;font-size:14px}}\n.pt-toast button{width:30px;height:30px;border-radius:50%;background:rgba(6,32,29,.15);color:#06201d;font-size:18px;line-height:1}\n/* ---------- Efeitos de TV ---------- */", 1)

# caminhos relativos -> absolutos (a página fica em /en/)
s = re.sub(r'(?<![/\w])(media|logos)/', r'/\1/', s)

# checagem: nada de português sobrando no texto visível
leftover = [w for w in ["Trabalhos", "Sobre</", "Contato<", "Ver trabalhos", "Enviar", "Mensagem", "parceria", "peças", "Filmes e campanhas", "Vamos criar"] if w in s.replace("Ver em português","")]
if leftover:
    raise SystemExit("Sobrou português: " + ", ".join(leftover))
os.makedirs(os.path.dirname(EN), exist_ok=True)
open(EN, "w", encoding="utf-8").write(s)
print("index.html (EN) gerado", len(s))
