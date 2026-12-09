#!/usr/bin/env python3
"""Gera en/index.html e es/index.html a partir de index.html (português).

Uso (na raiz do repositório):  python3 -I ferramentas/gerar_idiomas.py

Cada texto em português tem a tradução nas listas EN e ES abaixo.
Se um texto do index.html mudar e a tradução não for achada, o script
para e mostra qual trecho falta, para não publicar página pela metade.
Depois de gerar, procura palavras típicas do português que tenham sobrado.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://www.bitcoinbh.com.br"

BR = ('<svg class="bandeira" viewBox="0 0 30 20" role="img" aria-label="Português"><rect width="30" height="20" fill="#009C3B"/>'
      '<path d="M15 2.6 27.4 10 15 17.4 2.6 10z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.4" fill="#002776"/>'
      '<path d="M10.8 9.1c2.9-.5 5.9.2 8.3 1.9" stroke="#fff" stroke-width=".9" fill="none"/></svg>')
EN_FLAG = ('<svg class="bandeira" viewBox="0 0 30 20" role="img" aria-label="English"><rect width="30" height="20" fill="#fff"/>'
           '<path d="M13 0h4v20h-4zM0 8h30v4H0z" fill="#CE1124"/></svg>')
ES_FLAG = ('<svg class="bandeira" viewBox="0 0 30 20" role="img" aria-label="Español"><rect width="30" height="20" fill="#AA151B"/>'
           '<rect y="5" width="30" height="10" fill="#F1BF00"/></svg>')
IDIOMAS = {
    "pt": ("/", "pt-BR", "Versão em português", BR),
    "en": ("/en/", "en", "English version", EN_FLAG),
    "es": ("/es/", "es", "Versión en español", ES_FLAG),
}


def seletor(atual):
    partes = []
    for cod, (href, lang, titulo, svg) in IDIOMAS.items():
        if cod == atual:
            partes.append(f'<span aria-current="page" title="{titulo}">{svg}</span>')
        else:
            partes.append(f'<a href="{href}" hreflang="{lang}" lang="{lang}" title="{titulo}">{svg}</a>')
    return '<div class="idiomas" aria-label="Idioma / Language / Idioma">' + "".join(partes) + "</div>"


# (português, inglês, espanhol)
T = [
    # cabeçalho HTML
    ('<html lang="pt-BR">', '<html lang="en">', '<html lang="es">'),
    ('<title>Bitcoin BH | Comunidade Bitcoin em Belo Horizonte desde 2015</title>',
     '<title>Bitcoin BH | Bitcoin Community in Belo Horizonte since 2015</title>',
     '<title>Bitcoin BH | Comunidad Bitcoin en Belo Horizonte desde 2015</title>'),
    ('content="Bitcoin BH é a comunidade de bitcoin de Belo Horizonte desde 2015. Faz parte da UaiBit, com parceiros como BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin e W74."',
     'content="Bitcoin BH is the Bitcoin community of Belo Horizonte, Brazil, since 2015. Part of UaiBit, with partners such as BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin and W74."',
     'content="Bitcoin BH es la comunidad bitcoin de Belo Horizonte, Brasil, desde 2015. Parte de UaiBit, con socios como BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin y W74."'),
    (f'<link rel="canonical" href="{BASE}/">', f'<link rel="canonical" href="{BASE}/en/">', f'<link rel="canonical" href="{BASE}/es/">'),
    ('<meta property="og:locale" content="pt_BR">\n<meta property="og:locale:alternate" content="en_US">\n<meta property="og:locale:alternate" content="es_ES">',
     '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="pt_BR">\n<meta property="og:locale:alternate" content="es_ES">',
     '<meta property="og:locale" content="es_ES">\n<meta property="og:locale:alternate" content="pt_BR">\n<meta property="og:locale:alternate" content="en_US">'),
    ('<meta property="og:title" content="Bitcoin BH | Comunidade Bitcoin em Belo Horizonte desde 2015">',
     '<meta property="og:title" content="Bitcoin BH | Bitcoin Community in Belo Horizonte since 2015">',
     '<meta property="og:title" content="Bitcoin BH | Comunidad Bitcoin en Belo Horizonte desde 2015">'),
    ('content="Comunidade de bitcoin de BH desde 2015. Parte da UaiBit, com BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin e W74."',
     'content="Belo Horizonte Bitcoin community since 2015. Part of UaiBit, with BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin and W74."',
     'content="Comunidad bitcoin de Belo Horizonte desde 2015. Parte de UaiBit, con BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin y W74."'),
    (f'<meta property="og:url" content="{BASE}/">', f'<meta property="og:url" content="{BASE}/en/">', f'<meta property="og:url" content="{BASE}/es/">'),
    ('"description": "Comunidade de entusiastas de bitcoin de Belo Horizonte, criada em 2015.",',
     '"description": "Community of Bitcoin enthusiasts based in Belo Horizonte, Brazil, established in 2015.",',
     '"description": "Comunidad de entusiastas de bitcoin de Belo Horizonte, Brasil, creada en 2015.",'),
    ('"Autocustódia"', '"Self-custody"', '"Autocustodia"'),
    # cabeçalho da página
    ('Pular para o conteúdo', 'Skip to content', 'Saltar al contenido'),
    ('aria-label="Abrir menu"', 'aria-label="Open menu"', 'aria-label="Abrir menú"'),
    ('aria-label="Menu principal"', 'aria-label="Main menu"', 'aria-label="Menú principal"'),
    ('<a href="#sobre">Sobre</a>', '<a href="#sobre">About</a>', '<a href="#sobre">Nosotros</a>'),
    ('<a href="#encontros">Encontros e projetos</a>', '<a href="#encontros">Meetups &amp; projects</a>', '<a href="#encontros">Encuentros y proyectos</a>'),
    ('<a href="#parceiros">Parceiros</a>', '<a href="#parceiros">Partners</a>', '<a href="#parceiros">Socios</a>'),
    ('>Entrar no grupo</a>', '>Join the group</a>', '>Unirse al grupo</a>'),
    # hero
    ('Belo Horizonte · desde 2015', 'Belo Horizonte · since 2015', 'Belo Horizonte · desde 2015'),
    ('₿ Bitcoin agora: <strong>…</strong> <small>atualiza a cada minuto · mempool.space</small>',
     '₿ Bitcoin now: <strong>…</strong> <small>updates every minute · mempool.space</small>',
     '₿ Bitcoin ahora: <strong>…</strong> <small>se actualiza cada minuto · mempool.space</small>'),
    ('<meta property="og:image" content="https://www.bitcoinbh.com.br/api/og">',
     '<meta property="og:image" content="https://www.bitcoinbh.com.br/api/og?lang=en">',
     '<meta property="og:image" content="https://www.bitcoinbh.com.br/api/og?lang=es">'),
    ('// Cotação do bitcoin em dólar (fonte gratuita mempool.space). Se falhar, a caixinha fica escondida.',
     '// Bitcoin price in US dollars (free source mempool.space). Hidden if the source fails.',
     '// Precio del bitcoin en dólares (fuente gratuita mempool.space). Oculto si la fuente falla.'),
    ('<h1>A comunidade <span>Bitcoin</span> de Belo Horizonte</h1>',
     '<h1>The <span>Bitcoin</span> community of Belo Horizonte</h1>',
     '<h1>La comunidad <span>Bitcoin</span> de Belo Horizonte</h1>'),
    ('<p>Desde 2015 reunimos quem se interessa por bitcoin em BH para aprender, trocar experiências e crescer junto.</p>',
     '<p>Connect with Bitcoin enthusiasts in Belo Horizonte since 2015. Learn, share, and grow together.</p>',
     '<p>Desde 2015 reunimos a quienes se interesan por bitcoin en Belo Horizonte para aprender, compartir experiencias y crecer juntos.</p>'),
    ('>Entrar no grupo do WhatsApp</a>', '>Join WhatsApp Group</a>', '>Unirse al grupo de WhatsApp</a>'),
    ('>Conhecer a comunidade</a>', '>Learn More</a>', '>Conocer la comunidad</a>'),
    ('alt="Logo da Bitcoin BH"', 'alt="Bitcoin BH logo"', 'alt="Logo de Bitcoin BH"'),
    # faixa
    ('<p>A <strong>Bitcoin BH faz parte da <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a></strong>, em parceria com',
     '<p><strong>Bitcoin BH is part of <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a></strong>, in partnership with',
     '<p><strong>Bitcoin BH es parte de <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a></strong>, en alianza con'),
    ('<strong>Missão Bitcoin</strong> e <strong>W74</strong>.</p>', '<strong>Missão Bitcoin</strong> and <strong>W74</strong>.</p>', '<strong>Missão Bitcoin</strong> y <strong>W74</strong>.</p>'),
    # sobre
    ('<h2>Sobre a <span>Bitcoin BH</span></h2>', '<h2>About <span>Bitcoin BH</span></h2>', '<h2>Sobre <span>Bitcoin BH</span></h2>'),
    ('<p>A Bitcoin BH é uma comunidade de entusiastas de bitcoin de Belo Horizonte. Desde 2015 trabalhamos para levar educação e adoção do bitcoin à região.</p>',
     "<p>Bitcoin BH is a community of Bitcoin enthusiasts based in Belo Horizonte, Brazil. Established in 2015, we've been at the forefront of Bitcoin education and adoption in the region.</p>",
     '<p>Bitcoin BH es una comunidad de entusiastas de bitcoin de Belo Horizonte, Brasil. Desde 2015 llevamos educación y adopción de bitcoin a la región.</p>'),
    ('<h3>Desde 2015</h3><p>Uma das comunidades de bitcoin mais antigas do Brasil, com anos de experiência e conhecimento acumulado.</p>',
     '<h3>Since 2015</h3><p>One of the longest-running Bitcoin communities in Brazil with years of experience and knowledge.</p>',
     '<h3>Desde 2015</h3><p>Una de las comunidades bitcoin más antiguas de Brasil, con años de experiencia y conocimiento.</p>'),
    ('<h3>Comunidade em crescimento</h3><p>Centenas de pessoas trocam ideias, notícias e oportunidades sobre o ecossistema bitcoin.</p>',
     '<h3>Growing Community</h3><p>Join hundreds of members who share insights, news, and opportunities in the Bitcoin ecosystem.</p>',
     '<h3>Comunidad en crecimiento</h3><p>Cientos de personas comparten ideas, noticias y oportunidades del ecosistema bitcoin.</p>'),
    ('<h3>Conversas de verdade</h3><p>Discussões sobre a tecnologia, o mercado e a filosofia do bitcoin.</p>',
     '<h3>Active Discussions</h3><p>Engage in meaningful conversations about Bitcoin technology, markets, and philosophy.</p>',
     '<h3>Conversaciones reales</h3><p>Debates sobre la tecnología, el mercado y la filosofía de bitcoin.</p>'),
    # encontros
    ('<h2>Encontros e <span>projetos</span></h2>', '<h2>Meetups &amp; <span>projects</span></h2>', '<h2>Encuentros y <span>proyectos</span></h2>'),
    ('<p>Participe dos encontros para aprender, compartilhar conhecimento e conhecer outros bitcoiners de BH.</p>',
     '<p>Join us at our regular meetups to learn, share knowledge, and connect with fellow Bitcoin enthusiasts.</p>',
     '<p>Participa en los encuentros para aprender, compartir conocimiento y conocer a otros bitcoiners de Belo Horizonte.</p>'),
    ('alt="Banner do Belo Horizonte BitDevs"', 'alt="Belo Horizonte BitDevs banner"', 'alt="Banner de Belo Horizonte BitDevs"'),
    ('<span class="etiqueta">Encontros</span>', '<span class="etiqueta">Meetups</span>', '<span class="etiqueta">Encuentros</span>'),
    ('<p>Comunidade para quem quer discutir e participar da pesquisa e do desenvolvimento do Bitcoin. Os encontros tratam das últimas notícias, pull requests, temas técnicos, Lightning Network e outros projetos de código aberto.</p>',
     '<p>BitDevs is a community for those interested in discussing and participating in Bitcoin research and development. Our meetups cover the latest news, pull requests, technical topics, Lightning Network, and other open source projects.</p>',
     '<p>Comunidad para quienes quieren debatir y participar en la investigación y el desarrollo de Bitcoin. Los encuentros tratan las últimas noticias, pull requests, temas técnicos, Lightning Network y otros proyectos de código abierto.</p>'),
    ('>Participar pelo Meetup</a>', '>Join on Meetup</a>', '>Participar en Meetup</a>'),
    ('alt="Mapa de comércios da comunidade Bitcoin BH no BTC Map"', 'alt="Bitcoin BH merchant map on BTC Map"', 'alt="Mapa de comercios de la comunidad Bitcoin BH en BTC Map"'),
    ('<span class="etiqueta">Mapa</span>', '<span class="etiqueta">Map</span>', '<span class="etiqueta">Mapa</span>'),
    ('<h3>Onde pagar com bitcoin em BH</h3>', '<h3>Where to pay with bitcoin in BH</h3>', '<h3>Dónde pagar con bitcoin en Belo Horizonte</h3>'),
    ('<p>O mapa de comércios da comunidade Bitcoin BH no BTC Map.</p>', '<p>Merchant map of the Bitcoin BH community, on BTC Map.</p>', '<p>El mapa de comercios de la comunidad Bitcoin BH en BTC Map.</p>'),
    ('>Ver o mapa</a>', '>View Map</a>', '>Ver el mapa</a>'),
    ('alt="Workshop de autocustódia de bitcoin da UaiBit com Aqua Wallet"', 'alt="UaiBit and Aqua Wallet Bitcoin self-custody workshop"', 'alt="Taller de autocustodia de bitcoin de UaiBit con Aqua Wallet"'),
    ('Evento realizado · 21/04/2025', 'Past event · April 21, 2025', 'Evento realizado · 21/04/2025'),
    ('<h3>Workshop de autocustódia Aqua + UaiBit</h3>', '<h3>Aqua + UaiBit Self-Custody Workshop</h3>', '<h3>Taller de autocustodia Aqua + UaiBit</h3>'),
    ('<p>Treinamento prático organizado pela UaiBit com a Aqua Wallet e a Jan3, com apoio do Livecoins, para ensinar a guardar o próprio bitcoin com segurança.</p>',
     '<p>Hands-on training organized by UaiBit in collaboration with Aqua Wallet and Jan3, with support from Livecoins, teaching how to securely manage your own Bitcoin.</p>',
     '<p>Formación práctica organizada por UaiBit con Aqua Wallet y Jan3, con apoyo de Livecoins, para aprender a guardar el propio bitcoin con seguridad.</p>'),
    ('>Ver eventos da UaiBit</a>', '>See UaiBit events</a>', '>Ver eventos de UaiBit</a>'),
    ('alt="Logo do BitRaffle"', 'alt="BitRaffle logo"', 'alt="Logo de BitRaffle"'),
    ('Código aberto · GitHub', 'Open source · GitHub', 'Código abierto · GitHub'),
    ('<p>Solução de código aberto para sorteios 100% verificáveis na rede Bitcoin: transparente, segura e descentralizada.</p>',
     '<p>Open source solution for 100% verified raffles on the Bitcoin network. Transparent, secure, and decentralized raffle system.</p>',
     '<p>Solución de código abierto para sorteos 100% verificables en la red Bitcoin: transparente, segura y descentralizada.</p>'),
    ('>Ver o projeto</a>', '>View Project</a>', '>Ver el proyecto</a>'),
    ('alt="Logo do Livecoins"', 'alt="Livecoins logo"', 'alt="Logo de Livecoins"'),
    ('<span class="etiqueta">Notícias</span>', '<span class="etiqueta">News</span>', '<span class="etiqueta">Noticias</span>'),
    ('<p>Portal de notícias sobre bitcoin e criptomoedas no Brasil, com cotações em tempo real e ferramentas.</p>',
     "<p>Brazil's leading news portal for Bitcoin and cryptocurrencies, with real-time prices and tools.</p>",
     '<p>Portal de noticias sobre bitcoin y criptomonedas en Brasil, con cotizaciones en tiempo real y herramientas.</p>'),
    ('>Visitar o site</a>', '>Visit Website</a>', '>Visitar el sitio</a>'),
    # parceiros
    ('<h2>Parte da <span>UaiBit</span>, com parceiros</h2>', '<h2>Part of <span>UaiBit</span>, with partners</h2>', '<h2>Parte de <span>UaiBit</span>, con socios</h2>'),
    ('<p>A Bitcoin BH faz parte da UaiBit e caminha junto com quem constrói o bitcoin em Belo Horizonte.</p>',
     '<p>Bitcoin BH is part of UaiBit and works alongside the people building Bitcoin in Belo Horizonte.</p>',
     '<p>Bitcoin BH es parte de UaiBit y camina junto a quienes construyen bitcoin en Belo Horizonte.</p>'),
    ('alt="Logo da UaiBit"', 'alt="UaiBit logo"', 'alt="Logo de UaiBit"'),
    ('<span class="papel">Organização</span>', '<span class="papel">Organization</span>', '<span class="papel">Organización</span>'),
    ('<p>Bitcoin em Belo Horizonte e Minas Gerais: encontros, workshops e consultoria para empresas que querem adotar bitcoin com segurança.</p>',
     '<p>Bitcoin in Belo Horizonte and Minas Gerais: meetups, workshops and consulting for businesses adopting Bitcoin securely.</p>',
     '<p>Bitcoin en Belo Horizonte y Minas Gerais: encuentros, talleres y consultoría para empresas que quieren adoptar bitcoin con seguridad.</p>'),
    ('alt="Logo do BH BitDevs"', 'alt="BH BitDevs logo"', 'alt="Logo de BH BitDevs"'),
    ('<p>Encontros sobre pesquisa e desenvolvimento do Bitcoin, no formato de Seminário Socrático, hoje na UFMG.</p>',
     '<p>Socratic Seminar meetups on Bitcoin research and development, currently held at UFMG.</p>',
     '<p>Encuentros sobre investigación y desarrollo de Bitcoin, en formato de Seminario Socrático, hoy en la UFMG.</p>'),
    ('alt="Logo da Fedi"', 'alt="Fedi logo"', 'alt="Logo de Fedi"'),
    ('<p>App que junta carteira Lightning e chat. A Fedi apoia os encontros da UaiBit.</p>',
     '<p>An app that combines a Lightning wallet and chat. Fedi supports UaiBit meetups.</p>',
     '<p>App que une billetera Lightning y chat. Fedi apoya los encuentros de UaiBit.</p>'),
    ('alt="Logo do Clube Bitcoin UFMG"', 'alt="Clube Bitcoin UFMG logo"', 'alt="Logo del Clube Bitcoin UFMG"'),
    ('<p>Clube de bitcoin da UFMG. Os encontros do BH BitDevs acontecem hoje na universidade, junto com o clube.</p>',
     '<p>The Bitcoin club of UFMG (Federal University of Minas Gerais). BH BitDevs meetups are currently held at the university together with the club.</p>',
     '<p>Club de bitcoin de la UFMG (Universidad Federal de Minas Gerais). Los encuentros de BH BitDevs se realizan hoy en la universidad, junto con el club.</p>'),
    ('alt="Logo da Missão Bitcoin"', 'alt="Missão Bitcoin logo"', 'alt="Logo de Missão Bitcoin"'),
    ('<p>Eventos presenciais de bitcoin e autocustódia com Renato Trezoitão. A UaiBit apoia e participa das edições pelo Brasil e no Paraguai.</p>',
     '<p>In-person Bitcoin and self-custody events with Renato Trezoitão. UaiBit supports and takes part in editions across Brazil and in Paraguay.</p>',
     '<p>Eventos presenciales de bitcoin y autocustodia con Renato Trezoitão. UaiBit apoya y participa en las ediciones en Brasil y en Paraguay.</p>'),
    ('alt="Logo da W74"', 'alt="W74 logo"', 'alt="Logo de W74"'),
    ('<p>Pagamentos e stablecoins: infraestrutura de pagamentos, conversão de Pix em USDT e soluções para pagamentos internacionais.</p>',
     '<p>Payments and stablecoins: payment infrastructure, Pix-to-USDT conversion and international payment solutions.</p>',
     '<p>Pagos y stablecoins: infraestructura de pagos, conversión de Pix a USDT y soluciones para pagos internacionales.</p>'),
    ('<span class="papel">Parceiro</span>', '<span class="papel">Partner</span>', '<span class="papel">Socio</span>'),
    # chamada final
    ('<h2>Entre no grupo da <span>Bitcoin BH</span></h2>', '<h2>Join the <span>Bitcoin BH</span> group</h2>', '<h2>Únete al grupo de <span>Bitcoin BH</span></h2>'),
    ('<p>Converse com bitcoiners de Belo Horizonte, tire dúvidas, acompanhe as notícias e fique sabendo dos próximos encontros.</p>',
     '<p>Connect with Bitcoin enthusiasts in Belo Horizonte. Share knowledge, discuss news, and participate in events.</p>',
     '<p>Conversa con bitcoiners de Belo Horizonte, resuelve dudas, sigue las noticias y entérate de los próximos encuentros.</p>'),
    ('>Conhecer a UaiBit</a>', '>Visit UaiBit</a>', '>Conocer UaiBit</a>'),
    # banner do evento
    ('aria-label="Próximo evento"', 'aria-label="Upcoming event"', 'aria-label="Próximo evento"'),
    ('aria-label="Fechar aviso do evento"', 'aria-label="Close event notice"', 'aria-label="Cerrar aviso del evento"'),
    ('alt="Missão Bitcoin Ciudad del Este, 3ª edição, com Renato Trezoitão, 12 e 13 de dezembro"',
     'alt="Missão Bitcoin Ciudad del Este, 3rd edition, with Renato Trezoitão, December 12 and 13"',
     'alt="Missão Bitcoin Ciudad del Este, 3.ª edición, con Renato Trezoitão, 12 y 13 de diciembre"'),
    ('<strong>Missão Bitcoin Ciudad del Este · 3ª edição</strong><span>12 e 13 de dezembro de 2026 · Paraguai</span>',
     '<strong>Missão Bitcoin Ciudad del Este · 3rd edition</strong><span>December 12–13, 2026 · Paraguay</span>',
     '<strong>Missão Bitcoin Ciudad del Este · 3.ª edición</strong><span>12 y 13 de diciembre de 2026 · Paraguay</span>'),
    ('>Garantir ingresso</span>', '>Get your ticket</span>', '>Comprar entrada</span>'),
    # rodapé
    ('· parte da <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a>. Conteúdo educativo, não é recomendação de investimento.',
     '· part of <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a>. Educational content, not investment advice.',
     '· parte de <a href="https://uaibit.com.br/" target="_blank" rel="noopener">UaiBit</a>. Contenido educativo, no es recomendación de inversión.'),
    ('<span><a href="/en/" hreflang="en" lang="en">English</a> · <a href="/es/" hreflang="es" lang="es">Español</a></span>',
     '<span><a href="/" hreflang="pt-BR" lang="pt-BR">Português</a> · <a href="/es/" hreflang="es" lang="es">Español</a></span>',
     '<span><a href="/" hreflang="pt-BR" lang="pt-BR">Português</a> · <a href="/en/" hreflang="en" lang="en">English</a></span>'),
]

# palavras que denunciam português esquecido no texto visível
SUSPEITAS = re.compile(r"\b(não|você|encontros|parceiro|comunidade|também|então|pelo|pela|das|dos|nossa|nosso)\b", re.I)


def gerar(cod, col):
    t = (RAIZ / "index.html").read_text(encoding="utf-8")
    faltou = [pt[:90] for pt, *_ in T if pt not in t]
    if faltou:
        sys.exit("Texto do index.html sem tradução (mudou?):\n - " + "\n - ".join(faltou))
    for linha in T:
        t = t.replace(linha[0], linha[col])
    t, n = re.subn(r'<div class="idiomas".*?</div>', seletor(cod), t, flags=re.S)
    if n != 1:
        sys.exit("seletor de idiomas não encontrado")
    visivel = re.sub(r"<script.*?</script>|<[^>]+>", " ", t, flags=re.S)
    sobras = sorted(set(m.group(0) for m in SUSPEITAS.finditer(visivel)))
    destino = RAIZ / cod / "index.html"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(t, encoding="utf-8")
    print(f"{cod}/index.html gerado" + (f" (conferir: {', '.join(sobras)})" if sobras else ""))


if __name__ == "__main__":
    gerar("en", 1)
    gerar("es", 2)
