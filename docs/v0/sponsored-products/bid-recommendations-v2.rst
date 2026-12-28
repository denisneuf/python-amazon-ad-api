Bid Recommendations
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/2-0/openapi
    * - **Specification**
      - `https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-products/2-0/openapi.yaml <https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-products/2-0/openapi.yaml>`_
    * - **Class**
      - not implemented

.. _sp2-adgroupbidrecommendations:

get_ad_group_bid_recommendations
--------------------------------

GET /v2/sp/adGroups/{adGroupId}/bidRecommendations -- getAdGroupBidRecommendations

.. _sp2-keywordbidrecommendations:

get_keyword_bid_recommendations
-------------------------------

GET /v2/sp/keywords/{keywordId}/bidRecommendations -- getKeywordBidRecommendations

.. _sp2-createkeywordbidrecommendations:

create_keyword_bid_recommendations
----------------------------------

POST /v2/sp/keywords/bidRecommendations -- createKeywordBidRecommendations

.. _sp2-targetbidrecommendations:

get_bid_recommendations
-----------------------

POST /v2/sp/targets/bidRecommendations -- getBidRecommendations

.. warning::

   **DEPRECATED** - These endpoints are deprecated. Use Version 3 instead.