# Amazon Ads API v0 — árbol del sidebar (fuente de verdad)

Copiado del sidebar renderizado de
<https://advertising.amazon.com/API/docs/en-us/reference/v0-overview> el
2026-11-28, con `web_fetch` (`extractMode=text`). **Este fichero manda** sobre
cualquier agrupación que se recuerde de memoria: el 28 de noviembre se
descubrió que v0 es una lista plana de 31 entradas, sin anidar, y que varias
cosas (Exports, Ads data manager, Amazon Marketing Stream, Amazon Attribution,
Brand Home, Stores, Posts, Assets, Pre-moderation, Moderation, Change history,
Ad library) son entradas de primer nivel y no hijas de otra sección.

Regla del proyecto: el sidebar de `docs/v0.rst` lista **solo** las entradas
implementadas; `docs/v0/not_implemented.rst` (Coverage) lleva el árbol completo
con `yes`/`no`.

## Orden literal del vendor

```
Overview
Accounts
Reporting
Ads data manager
Exports
Retail Ad Service
Sponsored Products
Sponsored Brands
Sponsored Display
Sponsored TV
Amazon DSP
Amazon Marketing Cloud
Amazon Marketing Stream
Amazon Attribution
Billing & invoices
Portfolios
Recommendations & insights
Brand Home
Stores
Posts
Assets
Products
Discovery
Pre-moderation
Moderation
Change history
Ad library
Media Planning
Localization
Data provider
Deprecations
```

## Cómo volver a leerlo

`curl` devuelve la SPA vacía (57 KB, una sola línea de texto). Hay que
renderizar:

```python
web_fetch(url='https://advertising.amazon.com/API/docs/en-us/reference/v0-overview',
          extractMode='text')
```

La lista aparece entre `Amazon Ads API v0` y `feedback`.

## Qué tiene cada entrada en el vendor (hijos)

Las subsecciones que el vendor publica dentro de cada entrada. Sirven para ir
rellenando Coverage a medida que se implemente algo.

| Entrada | Hijos en el vendor |
|---|---|
| Accounts | Account management (beta), Profiles, Manager accounts, Test accounts, User invitations, User permissions, DSP Advertiser Accounts |
| Reporting | Version 3 reporting, Brand Metrics (beta), Brand Benchmarks, Store insights, Marketing Mix Modeling, Ads data manager, Exports |
| Retail Ad Service | Campaign management, Retailer identity |
| Sponsored Products | Version 3, Version 2 |
| Sponsored Brands | Version 4, Version 3, Category benchmark |
| Sponsored Display | Campaign management |
| Sponsored TV | Campaign management beta |
| Amazon DSP | Campaign management (Overview, Ad Group and Campaign, Conversion Tracking - Products, Targeting, Campaign flights, Target KPI recommendations, Bid adjustments, Inherited settings), Discovery (Product and Product Category, Apps, Domain lists, Advertised product categories, IAB content categories, Inventory source exchanges, Geo locations, Third-party target segments), Creative management (DSP ad creative, DSP ad creative association), Deal management (Deals management, Deals performance and exchanges, Deal proposals, Deal advertiser permissions, Inventory groups, Measurement beta), Audiences (Audience Create, Audience Edit, Delete, & Discovery, Combined audiences, Conversions, Frequency Savings Insight, Frequency groups, Frequency groups associations, Guidance, Performance+ insights (beta)), Seats (Seats, Seat IDs), Quick actions |
| Amazon Marketing Cloud | AMC administration, AMC reporting, Rule-based audiences, Advertiser data upload, Custom models |
| Billing & invoices | Billing, Account budgets |
| Portfolios | Budget Usage, Portfolios |
| Recommendations & insights | Partner opportunities, Overlapping audiences, Persona builder, Campaign diagnostics |
| Products | Product metadata, Product eligibility |
| Discovery | Targetable entities, Locations, Pre-moderation, Moderation, Change history, Ad library |
| Media Planning | Plan management (closed beta), Reach and performance forecasting, Historic reach |
| Localization | Localization, Validation configuration |
| Data provider | Record management, Hashed records |

Nota: en el sidebar del vendor, `Ads data manager` y `Exports` aparecen además
como entradas de primer nivel, al mismo nivel que Reporting. Es el vendor el
que duplica el nombre, no este documento.
