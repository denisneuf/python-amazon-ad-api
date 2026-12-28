Portfolios API
==============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-portfolios
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLPortfoliosContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLPortfoliosContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.portfolios.Portfolios``

Portfolios: create, query and update.

Headers: marked Scope + AccountId, as the contract declares both as
optional with ``Amazon-Ads-ClientId`` required, so ``selector=`` decides
when the credentials carry both identifiers: ``selector='profile_id'``
for one marketplace, ``selector='account_id'`` for all marketplaces.
Tested on 2026-12-28 with an account carrying profile, account and
manager identifiers: both selectors answered 429, a rate limit that says
nothing about the mark and has to be re-run.

.. autoclass:: ad_api.api.v1.portfolios.Portfolios
   :noindex:
   :no-members:

.. _v1-portfolios-create-portfolios:

create_portfolios
-----------------

POST /adsApi/v1/create/portfolios -- CreatePortfolio

.. automethod:: ad_api.api.v1.portfolios.Portfolios.create_portfolios
   :noindex:

.. _v1-portfolios-query-portfolios:

query_portfolios
----------------

POST /adsApi/v1/query/portfolios -- QueryPortfolio

.. automethod:: ad_api.api.v1.portfolios.Portfolios.query_portfolios
   :noindex:

.. _v1-portfolios-update-portfolios:

update_portfolios
-----------------

POST /adsApi/v1/update/portfolios -- UpdatePortfolio

.. automethod:: ad_api.api.v1.portfolios.Portfolios.update_portfolios
   :noindex:
