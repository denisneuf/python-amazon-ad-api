Global Recommendations
======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.GlobalRecommendations``

.. autoclass:: ad_api.api.sp.GlobalRecommendations
   :noindex:
   :no-members:

.. _sp3-global-multi-country-bid-tag:

Multi Country Theme-based bid recommendations
---------------------------------------------

.. _sp3-global_bidrec:

get_multi_country_bid_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/global/targets/bid/recommendations -- GetMultiCountryThemeBasedBidRecommendationForAdGroup_v1

.. automethod:: ad_api.api.sp.GlobalRecommendations.get_multi_country_bid_recommendations
   :noindex:

.. _sp3-global-keyword-targets-tag:

Keyword Targets
---------------

.. _sp3-global_kwrec:

list_multi_country_keyword_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/global/targets/keywords/recommendations/list -- getGlobalRankedKeywordRecommendation

.. automethod:: ad_api.api.sp.GlobalRecommendations.list_multi_country_keyword_recommendations
   :noindex: