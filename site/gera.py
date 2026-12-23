#!/usr/bin/env python3
# gera.py - monta o site e o blog da Marco Verde (23/12/2026, ordem do dono). So arquivos prontos: sem banco, sem servidor novo.
# Texto novo = um arquivo em posts/ (cabecalho, linha ---, texto) e rodar: python3 gera.py
# Texto com data no futuro fica fora ate o dia chegar. Nunca apaga nada da pasta de saida.
import datetime,glob,html,json,os,re,sys
A=os.path.dirname(os.path.abspath(__file__));O=os.environ.get('SITE_OUT','/opt/marcoverde/paginas');U='https://marcoverde.ia.br'
WA='https://wa.me/5522997761164?text=';V=os.environ.get('SITE_V','1')
HOJE=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=3)).strftime('%Y-%m-%d')
MES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
e=lambda s:html.escape(s,quote=True)
def zap(t):
    from urllib.parse import quote
    return WA+quote(t)
def dia(d): a,m,x=d.split('-');return '%d de %s de %s'%(int(x),MES[int(m)-1],a)
def ini(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\(((?:https?://|/)[^)\s]+)\)',lambda m:'<a href="%s"%s>%s</a>'%(m[2].replace('"','%22'),'' if m[2][0]=='/' else ' target="_blank" rel="noopener"',m[1]),s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<em>\1</em>',s)
CALC='''<form class="calc" onsubmit="return false" aria-label="Calculadora do trabalho repetitivo">
<label>Quantas pessoas fazem a tarefa<input id="k1" type="number" min="1" value="1" inputmode="numeric"></label>
<label>Minutos por dia, cada uma<input id="k2" type="number" min="1" value="90" inputmode="numeric"></label>
<label>Custo mensal de cada pessoa, com encargos (R$)<input id="k3" type="number" min="1" value="3000" inputmode="decimal"></label>
<label>Dias trabalhados no mês<input id="k4" type="number" min="1" max="31" value="22" inputmode="numeric"></label>
<label>Horas do contrato por mês<input id="k5" type="number" min="1" value="220" inputmode="numeric"></label>
<output id="kr" for="k1 k2 k3 k4 k5"></output></form>
<script>(function(){var g=function(i){return parseFloat(document.getElementById(i).value)||0};
function f(){var h=g('k1')*g('k2')/60*g('k4'),m=g('k5')?h*g('k3')/g('k5'):0,r=function(v){return v.toLocaleString('pt-BR',{style:'currency',currency:'BRL',maximumFractionDigits:0})};
document.getElementById('kr').innerHTML=m>0?'<b>'+r(m*12)+' por ano</b>São '+r(m)+' por mês, em '+h.toLocaleString('pt-BR',{maximumFractionDigits:1})+' horas de trabalho.':'Preencha todos os campos com números maiores que zero.'}
document.querySelector('.calc').addEventListener('input',f);f()})()</script>'''
def corpo(t):
    o=[]
    for b in re.split(r'\n\s*\n',t.strip()):
        l=b.strip().split('\n')
        if b.startswith('## '): o.append('<h2>%s</h2>'%ini(b[3:].strip()))
        elif b.strip()=='::calculadora::': o.append(CALC)
        elif l[0].startswith('> '): o.append('<blockquote><p>%s</p></blockquote>'%ini(' '.join(x.lstrip('> ') for x in l)))
        elif l[0].startswith('- '): o.append('<ul>%s</ul>'%''.join('<li>%s</li>'%ini(x[2:]) for x in l))
        elif re.match(r'\d+\. ',l[0]): o.append('<ol>%s</ol>'%''.join('<li>%s</li>'%ini(re.sub(r'^\d+\. ','',x)) for x in l))
        elif l[0].startswith('|'):
            c=[[y.strip() for y in x.strip().strip('|').split('|')] for x in l]
            o.append('<div class="rola" tabindex="0" role="region" aria-label="Tabela"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(''.join('<th scope="col">%s</th>'%ini(x) for x in c[0]),''.join('<tr>%s</tr>'%''.join('<td>%s</td>'%ini(x) for x in r) for r in c[2:])))
        else: o.append('<p>%s</p>'%ini(' '.join(l)))
    return '\n'.join(o)
def le():
    P=[]
    for f in sorted(glob.glob(A+'/posts/*.md')):
        c,t=open(f,encoding='utf-8').read().split('\n---\n',1);p=dict(x.split(': ',1) for x in c.strip().split('\n'))
        for k in ('titulo','descricao','slug','data','assunto'):
            if not p.get(k): sys.exit('PARADO: falta %s em %s'%(k,f))
        if not re.fullmatch(r'[a-z0-9-]+',p['slug']) or not re.fullmatch(r'\d{4}-\d\d-\d\d',p['data']): sys.exit('PARADO: slug ou data em '+f)
        p['min']=max(1,round(len(t.split())/200));p['corpo']=corpo(t);p['ordem']=os.path.basename(f)
        if p['data']<=HOJE: P.append(p)
        else: print('agendado',p['data'],p['slug'])
    P.sort(key=lambda p:p['ordem'],reverse=False);P.sort(key=lambda p:p['data'],reverse=True);return P
PINO='<svg class="pino" viewBox="0 14 88 72" aria-hidden="true"><path d="M0 26c5 0 8 7 15 7h6v34h-6c-7 0-10 7-15 7z"/><circle cx="52" cy="50" r="36"/></svg>'
ORG={'@type':'Organization','name':'Marco Verde','url':U+'/','logo':U+'/favicon.svg','sameAs':['https://www.instagram.com/marcoverde_automacaoes/','https://www.linkedin.com/in/marco-vinicius-5713b8136/','https://github.com/marcoverdeedu-ui','https://www.facebook.com/profile.php?id=61597610266589','https://www.tiktok.com/@marcoverde11']}
def pag(tit,des,url,miolo,ld,aba='',tipo='website'):
    m=lambda h,t,k:'<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if aba==k else '',t)
    return '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(t)s</title><meta name="description" content="%(d)s"><link rel="canonical" href="%(u)s"><meta name="theme-color" content="#000000">
<meta property="og:type" content="%(o)s"><meta property="og:site_name" content="Marco Verde"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="%(t)s"><meta property="og:description" content="%(d)s"><meta property="og:url" content="%(u)s"><meta property="og:image" content="%(b)s/assets/painel.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="alternate" type="application/rss+xml" title="Blog da Marco Verde" href="/feed.xml">
<link rel="preload" href="/assets/oswald.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css?v=%(v)s">
<script type="application/ld+json">%(l)s</script></head><body>
<a class="pular" href="#c">Ir para o conteúdo</a>
<header class="topo"><div class="w"><a class="lg" href="/"><img src="/assets/logo.svg" alt="Marco Verde, página inicial" width="150" height="38"></a><nav aria-label="Principal">%(n)s</nav><a class="bt" href="%(z)s">Conversar no WhatsApp</a></div></header>
<main id="c">%(m)s</main>
<footer class="rod"><div class="w"><div><img src="/assets/logo.svg" alt="" width="142" height="36" loading="lazy"><p>Sistemas com inteligência artificial para pequenas empresas. Menos trabalho repetitivo, mais empresa funcionando.</p></div>
<nav aria-label="Site"><a href="/#servicos">O que fazemos</a><a href="/blog/">Blog</a><a href="/ferramentas/">Ferramentas grátis</a><a href="/#sobre">Sobre</a></nav>
<nav aria-label="Redes sociais"><a href="https://www.instagram.com/marcoverde_automacaoes/">Instagram</a><a href="https://www.linkedin.com/in/marco-vinicius-5713b8136/">LinkedIn</a><a href="https://github.com/marcoverdeedu-ui">GitHub</a><a href="https://www.facebook.com/profile.php?id=61597610266589">Facebook</a><a href="https://www.tiktok.com/@marcoverde11">TikTok</a></nav>
<nav aria-label="Seus dados"><a href="/privacidade/">Privacidade</a><a href="/exclusao-de-dados/">Exclusão de dados</a></nav>
<p class="dir">© %(a)s Marco Verde. Todos os direitos reservados.</p></div></footer></body></html>
'''%dict(t=e(tit),d=e(des),u=U+url,o=tipo,b=U,v=V,l=json.dumps(ld,ensure_ascii=False).replace('</','<\\/'),n=m('/#servicos','O que fazemos','s')+m('/#como','Como trabalhamos','k')+m('/blog/','Blog','blog')+m('/ferramentas/','Ferramentas','fer')+m('/#sobre','Sobre','q'),z=zap('Oi! Vi o site da Marco Verde e quero conversar.'),m=miolo,a=HOJE[:4])
def itens(P): return '<ul class="txts">%s</ul>'%''.join('<li><a href="/blog/%s/"><span><b>%s</b>%s<br>%d min de leitura</span><div><h3>%s</h3><p>%s</p></div></a></li>'%(p['slug'],e(p['assunto']),'/'.join(p['data'].split('-')[::-1]),p['min'],e(p['titulo']),e(p['descricao'])) for p in P)
def fim(): return '<section class="fecho"><div class="w"><h2>Você conta a tarefa. A gente mostra o que dá para fazer.</h2><a class="bt gr" href="%s">Conversar no WhatsApp</a></div></section>'%zap('Oi! Tenho uma tarefa repetitiva na empresa e quero saber se dá para resolver.')
FJS="""<script>(function(){var f=document.querySelector('.fm');if(!f)return;var K='mv_origem',u={};try{var d=JSON.parse(localStorage.getItem(K)||'null');if(d&&Date.now()-new Date(d.em).getTime()<90*864e5)u=d;else{var q=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_content','utm_term','gclid','fbclid','ttclid'].forEach(function(c){if(q.get(c))u[c]=q.get(c)});u.referrer=/marcoverde\\.ia\\.br/.test(document.referrer)?'':document.referrer;u.pagina=location.pathname;u.em=new Date().toISOString();if(u.referrer||Object.keys(u).length>3)localStorage.setItem(K,JSON.stringify(u))}}catch(e){}
var M={nome:'Escreva o seu nome.',contato:'Escreva um telefone com DDD ou um e-mail válido.',empresa:'Escreva o nome da empresa.',problema:'Conte o problema em uma frase, com pelo menos três palavras.'},er=f.querySelector('.er'),b=f.querySelector('button');
function erro(c,t){f.querySelectorAll('[aria-invalid]').forEach(function(x){x.removeAttribute('aria-invalid')});er.textContent=t;var i=c&&f.elements[c];if(i){i.setAttribute('aria-invalid','true');i.focus()}}
f.addEventListener('submit',function(e){e.preventDefault();var p={isca:f.dataset.isca,pagina:location.pathname,utm:u};['nome','contato','empresa','problema','site'].forEach(function(c){p[c]=f.elements[c].value.trim()});
for(var c in M)if(!p[c])return erro(c,M[c]);er.textContent='';b.disabled=true;var t=b.textContent;b.textContent='Enviando';
fetch('https://fkhefdpizubpztpxcegn.supabase.co/functions/v1/site-form',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(p)}).then(function(r){return r.json()}).then(function(r){b.disabled=false;b.textContent=t;if(!r.ok)return erro(r.campo,M[r.campo]||'Não foi possível enviar agora. Tente de novo em alguns minutos.');
var o=f.parentNode.querySelector('.ok');f.hidden=true;o.hidden=false;var a=o.querySelector('a[data-b]');if(a&&r.baixar)a.href=r.baixar;o.focus()}).catch(function(){b.disabled=false;b.textContent=t;erro('','Sem conexão com o servidor. Confira a internet e tente de novo.')})})})()</script>"""
def form(isca,botao,ok):
    return '<div class="fmx"><form class="fm" data-isca="%s" novalidate><label>Seu nome<input name="nome" autocomplete="name" maxlength="80" required></label><label>Telefone ou e-mail<input name="contato" autocomplete="off" maxlength="120" required></label><label>Nome da empresa<input name="empresa" autocomplete="organization" maxlength="100" required></label><label class="l">Qual é o maior problema da sua empresa hoje?<textarea name="problema" rows="3" maxlength="1000" required></textarea></label><label class="pt" aria-hidden="true">Não preencha<input name="site" tabindex="-1" autocomplete="off"></label><p class="er" role="alert"></p><button class="bt" type="submit">%s</button><p class="lg">Vou usar esses dados para falar com você sobre o problema que contou. Não repasso a ninguém. Veja a <a href="/privacidade/">política de privacidade</a>.</p></form><div class="ok" hidden tabindex="-1">%s</div></div>'%(isca,botao,ok)+FJS
def conte(isca): return '<section class="cont" id="contato"><div class="w"><div><h2>Qual é o maior problema da sua empresa hoje?</h2><p>Escreva do jeito que você contaria para um amigo. Eu leio e respondo dizendo se dá para resolver com tecnologia ou se o caminho é outro.</p></div>'+form(isca,'Enviar','<h3>Recebi.</h3><p>Vou ler o que você escreveu e responder pelo contato que deixou.</p>')+'</div></section>'
def ferramentas():
    T=[('/ferramentas/gravar-reuniao/','Gravador de reuniões','Extensão do Chrome que guarda as legendas e o áudio das reuniões do Google Meet e do Microsoft Teams no seu computador.','Conhecer a extensão'),('/blog/quanto-custa-uma-tarefa-repetitiva/','Calculadora do trabalho repetitivo','Descubra quanto custa por ano aquela tarefa que alguém copia, digita de novo ou responde igual todo dia.','Fazer a conta')]
    m='<div class="capab"><div class="w"><h1>Ferramentas grátis para a sua empresa</h1><p>Pequenos programas que a Marco Verde fez para resolver uma tarefa por vez.</p></div></div><div class="claro lista"><div class="w"><ul class="txts fer">'+''.join('<li><a href="%s"><span><b>Grátis</b></span><div><h2>%s</h2><p>%s</p><p class="ir">%s</p></div></a></li>'%t for t in T)+'</ul></div></div>'+conte('ferramentas')
    grava('ferramentas/index.html',pag('Ferramentas grátis para pequenas empresas | Marco Verde','Gravador de reuniões e calculadora do trabalho repetitivo, de graça, para pequenas empresas.','/ferramentas/',m,{'@context':'https://schema.org','@type':'CollectionPage','name':'Ferramentas grátis','url':U+'/ferramentas/','publisher':ORG},'fer'))
    m='<div class="capab"><div class="w"><h1>Grave a reunião e preste atenção no cliente</h1><p>Uma extensão gratuita para o Chrome que guarda as legendas e o áudio das reuniões do Google Meet e do Microsoft Teams. Tudo fica no seu computador.</p></div></div><section class="baixa"><div class="w"><div><h2>O que ela faz</h2><ul><li>Salva as legendas da reunião em texto, para você reler e copiar.</li><li>Grava o áudio, seu e de quem está do outro lado.</li><li>Guarda tudo no seu computador. Nada vai para a Marco Verde nem para a nuvem.</li></ul><h2>Como instalar</h2><ol><li>Baixe o arquivo e extraia em uma pasta que você não vá apagar.</li><li>No Chrome, abra <b>chrome://extensions</b> e ligue o <b>Modo do desenvolvedor</b>, no alto à direita.</li><li>Clique em <b>Carregar sem compactação</b> e escolha a pasta.</li><li>Entre na reunião, ligue as legendas e clique no ícone da extensão.</li></ol><p class="nt">Funciona no Chrome do computador. Ainda não está na loja do Chrome, por isso a instalação é feita à mão. Avise os participantes antes de gravar.</p></div><div><h2>Baixar de graça</h2>'+form('gravar-reuniao','Liberar o download','<h3>Pronto, pode baixar.</h3><p>Depois siga os quatro passos da instalação.</p><p><a class="bt" data-b href="/ferramentas/gravar-reuniao/" download>Baixar a extensão</a></p>')+'</div></div></section><section class="claro"><div class="w"><h2>Para usar melhor</h2><p style="margin:16px 0 0"><a href="/blog/reuniao-de-vendas-o-que-anotar/">Reunião de vendas: como não perder o que o cliente falou</a></p></div></section>'
    grava('ferramentas/gravar-reuniao/index.html',pag('Gravar reunião do Google Meet e Teams de graça | Marco Verde','Extensão gratuita do Chrome que salva as legendas e grava o áudio da reunião no seu computador.','/ferramentas/gravar-reuniao/',m,{'@context':'https://schema.org','@type':'SoftwareApplication','name':'MV Reunião','applicationCategory':'BusinessApplication','operatingSystem':'Chrome','offers':{'@type':'Offer','price':'0','priceCurrency':'BRL'},'publisher':ORG},'fer'))
def grava(p,s):
    f=O+'/'+p;os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(s);print('ok',p)
def main():
    P=le();h=open(A+'/home.html',encoding='utf-8').read()
    for k,v in (('{PINO}',PINO),('{TEXTOS}',itens(P[:3])),('{FIM}',conte('site')+fim()),('{ZAP}',zap('Oi! Vi o site da Marco Verde e quero conversar.'))): h=h.replace(k,v)
    grava('index.html',pag('Marco Verde | Automação com IA para pequenas empresas','Atendimento no WhatsApp com inteligência artificial, painéis de gestão e integração de sistemas para pequenas empresas. Menos trabalho repetitivo.','/',h,{'@context':'https://schema.org','@graph':[ORG,{'@type':'WebSite','name':'Marco Verde','url':U+'/','inLanguage':'pt-BR'}]}))
    grava('blog/index.html',pag('Blog da Marco Verde | Tecnologia para pequenos negócios','Leis, impostos, custos e equipe: como a tecnologia ajuda o pequeno negócio a gastar menos e vender mais.','/blog/','<div class="capab"><div class="w"><h1>Tecnologia para pequenos negócios</h1><p>Leis que mudam, impostos, custos e equipe. Tudo explicado para quem toca a empresa, com fonte e sem enrolação.</p></div></div><div class="claro lista"><div class="w">'+itens(P)+'</div></div>'+conte('blog'),{'@context':'https://schema.org','@type':'Blog','name':'Blog da Marco Verde','url':U+'/blog/','inLanguage':'pt-BR','publisher':ORG},'blog'))
    for p in P:
        u='/blog/%s/'%p['slug'];o=[x for x in P if x is not p][:2]
        m='<article><header class="capa"><div class="w"><div class="c"><p class="cat"><a href="/blog/">Blog</a>, %s</p><h1>%s</h1><p>%s</p><p class="de">Por Vinícius, da Marco Verde, em <time datetime="%s">%s</time>. Leitura de %d minutos.</p></div></div></header><div class="corpo"><div class="w"><div class="c">%s<div class="autor"><p><strong>Vinícius</strong> é o fundador da Marco Verde. Trabalhou anos com vendas, dá aula de tecnologia e hoje constrói sistemas que tiram o trabalho repetitivo de pequenas empresas.</p><a class="bt" href="%s">Tirar uma dúvida no WhatsApp</a></div></div></div></div></article>'%(e(p['assunto'].lower()),e(p['titulo']),e(p['descricao']),p['data'],dia(p['data']),p['min'],p['corpo'],zap('Oi! Li o texto "%s" e quero tirar uma dúvida.'%p['titulo']))
        if o: m+='<div class="mais"><div class="w"><h2>Leia também</h2><div class="claro" style="background:none">%s</div></div></div>'%itens(o)
        m+=conte('blog')
        ld={'@context':'https://schema.org','@type':'BlogPosting','headline':p['titulo'],'description':p['descricao'],'datePublished':p['data'],'dateModified':p.get('atualizado',p['data']),'inLanguage':'pt-BR','keywords':p.get('palavras',''),'mainEntityOfPage':U+u,'image':U+'/assets/painel.jpg','author':{'@type':'Person','name':'Marco Vinícius','url':'https://www.linkedin.com/in/marco-vinicius-5713b8136/'},'publisher':ORG}
        grava(u[1:]+'index.html',pag(p['titulo']+' | Marco Verde',p['descricao'],u,m,ld,'blog','article'))
    ferramentas()
    L=[('/ferramentas/',None),('/ferramentas/gravar-reuniao/',None),('/',HOJE),('/blog/',P[0]['data'] if P else HOJE)]+[('/blog/%s/'%p['slug'],p.get('atualizado',p['data'])) for p in P]
    if os.path.exists(O+'/lp/index.html'): L.append(('/lp/',None))
    grava('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s%s</loc>%s</url>\n'%(U,a,'<lastmod>%s</lastmod>'%b if b else '') for a,b in L)+'</urlset>\n')
    grava('robots.txt','User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n'%U)
    grava('feed.xml','<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Blog da Marco Verde</title><link>%s/blog/</link><description>Tecnologia para pequenos negócios</description><language>pt-BR</language>'%U+''.join('<item><title>%s</title><link>%s/blog/%s/</link><guid>%s/blog/%s/</guid><description>%s</description><pubDate>%s</pubDate></item>'%(e(p['titulo']),U,p['slug'],U,p['slug'],e(p['descricao']),datetime.datetime.strptime(p['data'],'%Y-%m-%d').strftime('%a, %d %b %Y 09:00:00 -0300')) for p in P[:20])+'</channel></rss>\n')
    print('textos no ar',len(P))
main()
