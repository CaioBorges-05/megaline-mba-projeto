# Fluxo de Vendas Completo — Método 360

## 1. Visão geral do funil

```
Instagram (@caioborges360)
   conteúdo orgânico (feed, reels, stories) + link na bio
        │
        ▼
site/lp.html — Landing page do tripwire
   "Checklist de Diagnóstico de Funil" — R$ 14,90
        │
        ▼
site/checkout.html — Checkout
   Order bump: + Kit de 50 Scripts de Vendas (+R$ 19,00)
        │
        ▼
   [handoff para Hotmart/Kiwify — pagamento real: PIX, cartão, boleto]
        │
        ▼
site/obrigado.html — Página de obrigado
   Upsell 1 clique: Método 360 completo (R$ 47 → R$ 37 na oferta pós-compra)
      ├─ Aceitou → checkout de upsell (Hotmart/Kiwify)
      └─ Recusou → Downsell: Planilha de Métricas de Funil (R$ 27)
             ├─ Aceitou → checkout de downsell (Hotmart/Kiwify)
             └─ Recusou → tela final + CTA para seguir no Instagram
        │
        ▼
Entrega automática (Hotmart/Kiwify) por e-mail + área de membros da plataforma
```

Ticket médio potencial se o cliente aceitar tudo: **R$ 14,90 + R$ 19 + R$ 37 = R$ 70,90**.

## 2. O que já está pronto neste repositório

| Item | Caminho | Status |
|---|---|---|
| Branding e posicionamento | `marketing/branding.md` | ✅ pronto |
| Copy mestre (persona, oferta, preços) | `marketing/copy-mestre.md` | ✅ pronto |
| E-book principal (PDF) | `produtos/ebook-funil-360/Metodo360-O-Funil-que-Vende-Todos-os-Dias.pdf` | ✅ pronto |
| Kit de 50 Scripts (PDF) | `produtos/kit-scripts-vendas/Kit-50-Scripts-de-Vendas.pdf` | ✅ pronto |
| Checklist de Diagnóstico (PDF) | `produtos/checklist-diagnostico-funil/Checklist-Diagnostico-de-Funil.pdf` | ✅ pronto |
| Planilha de Métricas (XLSX) | `produtos/planilha-metricas-funil/Planilha-Metricas-Funil.xlsx` | ✅ pronto (ver nota técnica abaixo) |
| Site institucional | `site/index.html` | ✅ pronto |
| Landing page do tripwire | `site/lp.html` | ✅ pronto |
| Checkout (UI) | `site/checkout.html` | ✅ pronto — **precisa de configuração** |
| Obrigado + upsell/downsell | `site/obrigado.html` | ✅ pronto — **precisa de configuração** |
| Estratégia de Instagram | `instagram/estrategia.md` | ✅ pronto |

### Nota técnica — Planilha de Métricas
As fórmulas da planilha foram escritas e conferidas manualmente (lógica de CAC, LTV, taxas de conversão). Não foi possível rodar a recalculação automática via LibreOffice neste ambiente (o processo trava por limitação do sandbox). Isso **não afeta o produto final**: qualquer Excel, Google Sheets ou LibreOffice recalcula as fórmulas automaticamente ao abrir o arquivo — é o comportamento padrão desses programas. Recomenda-se abrir o arquivo uma vez antes de publicar, só pra conferir visualmente.

## 3. O que falta você configurar (fora do que uma IA consegue fazer sozinha)

Estes passos exigem contas reais e decisões de negócio — preparei tudo pra ficar rápido:

### 3.1 Hotmart ou Kiwify (obrigatório para vender de verdade)
1. Criar conta em [Hotmart](https://hotmart.com) ou [Kiwify](https://kiwify.com.br).
2. Cadastrar 4 produtos com os preços definidos em `copy-mestre.md`:
   - Checklist de Diagnóstico de Funil — R$ 14,90
   - Kit de 50 Scripts de Vendas (como order bump do Checklist) — R$ 19,00
   - Método 360 — O Funil que Vende Todos os Dias — R$ 47 (com cupom/oferta pós-compra de R$ 37)
   - Planilha de Métricas de Funil — R$ 27
3. Fazer upload dos arquivos finais de `produtos/*/`.
4. Copiar as URLs de checkout geradas pela plataforma.
5. Substituir os placeholders no código:
   - `site/checkout.html` → variáveis `CHECKOUT_URL_BASE` e `CHECKOUT_URL_WITH_BUMP`
   - `site/obrigado.html` → variáveis `UPSELL_CHECKOUT_URL` e `DOWNSELL_CHECKOUT_URL`

### 3.2 Domínio e hospedagem
- Registrar um domínio (sugestão em `branding.md`: caioborges.com.br).
- Publicar a pasta `site/` em qualquer host de arquivo estático: Vercel, Netlify, GitHub Pages ou Cloudflare Pages (todos têm plano gratuito suficiente pra esse site).
- Apontar o domínio para o host escolhido.

### 3.3 Instagram
- Criar/ajustar o perfil `@caioborges360` (ou o handle escolhido) com a bio de `instagram/estrategia.md`.
- Colocar o link da LP (`site/lp.html`, já publicada no domínio) no campo de link da bio — ideal usar um link direto, sem necessidade de linktree, já que há só uma oferta principal de entrada.

### 3.4 E-mail de entrega
- Hotmart/Kiwify já entregam o PDF/XLSX automaticamente por e-mail após a compra — não é necessário configurar isso manualmente, só confirmar que o arquivo certo está anexado a cada produto no passo 3.1.

## 4. Métricas para acompanhar depois do lançamento

Usar a própria `Planilha de Métricas de Funil` (produto nº4) pra acompanhar:
- Taxa de conversão da LP (visitas → checkout iniciado)
- Taxa de conversão do checkout (checkout iniciado → pago)
- Taxa de aceitação do order bump
- Taxa de aceitação do upsell e do downsell
- CAC, se houver investimento em tráfego pago
