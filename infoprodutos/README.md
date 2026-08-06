# Método 360 — Infoprodutos de Caio Borges

Linha de infoprodutos sobre **vendas e funis de conversão**, baseada na trajetória profissional real de Caio Borges (18+ anos liderando marketing e vendas em operações internacionais). Este diretório contém tudo que foi construído: produtos, site de vendas, checkout, estratégia de Instagram e a documentação do funil completo.

## Comece por aqui

1. **`marketing/funil-de-vendas.md`** — visão geral do fluxo de ponta a ponta e o checklist do que falta configurar (Hotmart/Kiwify, domínio, Instagram).
2. **`marketing/branding.md`** — identidade de marca, paleta, posicionamento.
3. **`marketing/copy-mestre.md`** — persona, oferta, preços e copy de referência.

## Estrutura

```
infoprodutos/
├── produtos/
│   ├── ebook-funil-360/              → Método 360 (produto principal, PDF)
│   ├── kit-scripts-vendas/           → Kit de 50 Scripts de Vendas (PDF, order bump)
│   ├── checklist-diagnostico-funil/  → Checklist de Diagnóstico (PDF, tripwire)
│   └── planilha-metricas-funil/      → Planilha de Métricas de Funil (XLSX)
├── site/
│   ├── index.html      → site institucional
│   ├── lp.html          → landing page de vendas do tripwire
│   ├── checkout.html    → checkout (order bump incluso)
│   └── obrigado.html    → página de obrigado com upsell/downsell
├── instagram/
│   └── estrategia.md    → bio, pilares, calendário editorial, posts prontos
└── marketing/
    ├── branding.md
    ├── copy-mestre.md
    └── funil-de-vendas.md
```

## Como visualizar o site localmente

```bash
cd infoprodutos/site
python3 -m http.server 8000
# abrir http://localhost:8000
```

## Próximos passos (ação humana necessária)

Ver seção 3 de `marketing/funil-de-vendas.md` — cadastro no Hotmart/Kiwify, domínio e publicação do site, e configuração do Instagram.
