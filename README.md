# Bitcoin BH — site bitcoinbh.com.br

Site da comunidade **Bitcoin BH** (Belo Horizonte, desde 2015), que faz parte da **UaiBit**, em parceria com BH BitDevs, Fedi, Clube Bitcoin UFMG, Missão Bitcoin e W74.

- HTML estático (mesmo método do site da Chopp BH): `index.html` (português), `en/index.html` (inglês), `es/index.html` (espanhol), `estilo.css`, `img/`.
- **Idiomas:** edite só o `index.html` (português) e rode `python3 -I ferramentas/gerar_idiomas.py`. Ele gera `en/` e `es/` e para se algum texto ficar sem tradução. Seletor com bandeirinhas, igual ao da Chopp BH.
- **Banner flutuante** do evento Missão Bitcoin Ciudad del Este (12 e 13/12/2026): some sozinho a partir de 14/12/2026 e pode ser fechado pelo visitante.
- **Cotação do bitcoin em dólar:** caixinha no topo (atualiza a cada minuto, fonte mempool.space) e imagem de compartilhamento dinâmica `api/og.js` (logo + preço, cache de 5 min). Se a fonte falhar, o preço some; nunca é inventado.
- Deploy: Vercel do diretor (projeto `bitcoinbh`), a cada push no `main`.
- SEO: title, description, canonical, hreflang, Open Graph, dados estruturados (Organization + WebSite), `sitemap.xml` e `robots.txt`.
- `arquivo/copia-original-2026-12-08.zip`: cópia fiel do site anterior (Next.js gerado no v0.dev), baixada em 08/12/2026 antes da troca. Não vai para o ar (`.vercelignore`).
- O diagnóstico de 08/12/2026 (acessos da pessoa desligada) fica no repositório privado `uaibit-oficial/comunicacao`.

## Origem das imagens

| Arquivo | Fonte |
|---|---|
| `bitcoin-bh-logo`, `workshop-autocustodia`, `btcmap-bitcoinbh`, `bitraffle`, `livecoins`, `uaibit`, `bitdevs-banner` | site anterior bitcoinbh.com.br (convertidas para WebP) |
| `bh-bitdevs.webp` | logo oficial em bhbitdevs.org |
| `fedi.webp` | logo oficial em fedi.xyz |
| `clube-bitcoin-ufmg.webp` | site da UaiBit (o clube não tem site próprio) |
| `missao-bitcoin.webp` | logo oficial em missaobitcoin.com.br |
| `w74.webp` | logo oficial em w74.com.br |
| `evento-missao-cde.webp` | arte oficial do evento na página de ingressos (pagtickets) |
| `og-bitcoinbh.jpg` | recorte 1200x630 da foto do workshop |
