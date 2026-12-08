# Diagnóstico do bitcoinbh.com.br (08/12/2026, só leitura)

Feito por Narcelio a pedido do diretor. Nada foi alterado em conta externa.

## Onde o site está hoje

| Item | Situação |
|---|---|
| Titular do domínio (registro.br, consulta pública RDAP) | **Dannilo Fernandes de Souza** (o diretor). Contatos administrativo e técnico: DAFSO454, também o diretor |
| Criado / expira | 17/03/2025 / **17/03/2030** |
| Servidores DNS | `e.sec.dns.br`, `f.sec.dns.br` (DNS do próprio registro.br) |
| Registro `bitcoinbh.com.br` | A → `76.76.21.21` (Vercel) |
| Registro `www.bitcoinbh.com.br` | CNAME → `cname.vercel-dns.com` (Vercel) |
| E-mail (MX, SPF, DKIM, DMARC) | **não existe** nenhum |
| TXT de verificação (Google etc.) | **não existe** nenhum |
| Hospedagem | Vercel, mas **numa conta que não é a do diretor**: o domínio não aparece na equipe "dannilobr's projects" |
| Tecnologia | Next.js gerado no v0.dev, uma página só, em inglês |
| GA4 / Search Console | nenhum código de medição na página; sem verificação por DNS |
| sitemap.xml / robots.txt | não existem (erro 404) |

## Quais acessos a pessoa desligada ainda pode ter

1. **Vercel (o mais importante).** O projeto que publica o site está na conta dela. Ela pode trocar o conteúdo a qualquer momento enquanto o DNS apontar para a Vercel e o domínio estiver no projeto dela. Isso acaba quando o domínio for colocado no projeto `bitcoinbh` da Vercel do diretor. Como o domínio está em outra conta, a Vercel pede para provar a posse com um registro TXT `_vercel` no registro.br, e depois disso o projeto antigo perde o domínio.
2. **Código do site antigo.** O código está no v0.dev e/ou no GitHub dela. Já não importa: a cópia fiel está em `arquivo/copia-original-2026-12-08.zip`.
3. **registro.br.** Os dados públicos mostram só o diretor como titular e contatos. Falta conferir, com o diretor logado, se há **outros usuários com permissão** no domínio (menu de permissões e procuradores do registro.br).
4. **Grupo do WhatsApp** (link no site). Conferir quem são os administradores do grupo.
5. **GA4 e Search Console.** Não há sinal de que existam. Vamos criar no Google do diretor.
6. **Redes sociais da Bitcoin BH**, se existirem. O site antigo não lista nenhuma; perguntar ao diretor.

## Consequência para a troca

O A e o CNAME já apontam para a Vercel, e continuam iguais. A "troca de DNS" vira **acrescentar um TXT de verificação** (`_vercel`), se a Vercel pedir. Nenhum registro atual precisa ser apagado.
