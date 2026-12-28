Labels API
==========

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-labels
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLLabelsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLLabelsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.labels.Labels``

Labels: query.

Headers: marked AccountId only, as the contract declares ``Amazon-Ads-
AccountId`` and ``Amazon-Ads-ClientId`` as required, with no Scope.
Tested on 2026-12-28: the query answered 401 with an account carrying
profile, account and manager identifiers and with a Scope-only account,
a permissions answer and no 200 yet.

.. autoclass:: ad_api.api.v1.labels.Labels
   :noindex:
   :no-members:

.. _v1-labels-query-labels:

query_labels
------------

POST /adsApi/v1/query/labels -- QueryLabel

.. automethod:: ad_api.api.v1.labels.Labels.query_labels
   :noindex:
