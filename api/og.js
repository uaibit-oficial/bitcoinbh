// Imagem de compartilhamento (WhatsApp, Telegram, redes) com a logo e a cotação do bitcoin em dólar.
// Fonte da cotação: mempool.space (gratuita, sem chave). Se a fonte falhar, a imagem sai sem o preço (nunca inventa valor).
import { ImageResponse } from '@vercel/og';

export const config = { runtime: 'edge' };

const TEXTOS = {
  pt: { sub: 'Comunidade Bitcoin de Belo Horizonte desde 2015', rot: 'Bitcoin agora', em: 'Cotação de', fuso: '(Brasília)', loc: 'pt-BR' },
  en: { sub: 'Bitcoin community of Belo Horizonte since 2015', rot: 'Bitcoin now', em: 'Price as of', fuso: '(Brasília time)', loc: 'en-US' },
  es: { sub: 'Comunidad Bitcoin de Belo Horizonte desde 2015', rot: 'Bitcoin ahora', em: 'Cotización del', fuso: '(Brasilia)', loc: 'es-ES' },
};

async function cotacao() {
  try {
    const r = await fetch('https://mempool.space/api/v1/prices', { signal: AbortSignal.timeout(4000) });
    if (!r.ok) return null;
    const d = await r.json();
    return typeof d.USD === 'number' && d.USD > 0 ? d.USD : null;
  } catch { return null; }
}

export default async function handler(req) {
  const url = new URL(req.url);
  const t = TEXTOS[url.searchParams.get('lang')] || TEXTOS.pt;
  const usd = await cotacao();
  const agora = new Date().toLocaleString(t.loc, { timeZone: 'America/Sao_Paulo', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });
  const preco = usd ? 'US$ ' + Math.round(usd).toLocaleString(t.loc) : null;
  // Logo embutida no próprio programa (não depende de buscar no site, que nas prévias é protegido)
  const logo = await fetch(new URL('../img/bitcoin-bh-logo-512.png', import.meta.url)).then((r) => r.arrayBuffer());

  const imagem = new ImageResponse(
    {
      type: 'div',
      props: {
        style: { width: '100%', height: '100%', display: 'flex', alignItems: 'center', background: 'radial-gradient(circle at 85% 10%, #3a2408 0%, #0e0e10 60%)', color: '#ececec', padding: '60px 70px', fontFamily: 'sans-serif' },
        children: [
          { type: 'img', props: { src: logo, width: 330, height: 330, style: { borderRadius: 999, boxShadow: '0 0 0 14px rgba(247,147,26,.18)' } } },
          {
            type: 'div',
            props: {
              style: { display: 'flex', flexDirection: 'column', marginLeft: 60, flex: 1 },
              children: [
                { type: 'div', props: { style: { fontSize: 72, fontWeight: 800, color: '#fff' }, children: 'Bitcoin BH' } },
                { type: 'div', props: { style: { fontSize: 30, color: '#a3a3a8', marginTop: 6 }, children: t.sub } },
                ...(preco ? [
                  { type: 'div', props: { style: { fontSize: 30, color: '#f7931a', marginTop: 44 }, children: t.rot } },
                  { type: 'div', props: { style: { fontSize: 96, fontWeight: 800, color: '#f7931a', lineHeight: 1.05 }, children: preco } },
                  { type: 'div', props: { style: { fontSize: 22, color: '#a3a3a8', marginTop: 10 }, children: `${t.em} ${agora} ${t.fuso} · mempool.space` } },
                ] : [
                  { type: 'div', props: { style: { fontSize: 34, color: '#f7931a', marginTop: 44 }, children: 'bitcoinbh.com.br' } },
                ]),
              ],
            },
          },
        ],
      },
    },
    {
      width: 1200,
      height: 630,
    },
  );
  // A biblioteca acrescenta "guardar por 1 ano"; trocamos por 5 minutos para o preço não ficar velho.
  return new Response(imagem.body, {
    status: 200,
    headers: {
      'Content-Type': 'image/png',
      'Cache-Control': 'public, max-age=0, s-maxage=300, stale-while-revalidate=600',
    },
  });
}
