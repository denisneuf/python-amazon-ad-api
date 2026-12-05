3.0
===

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/3-0/openapi.yaml

.. warning::

    **Partly deprecated.** ``/sb/campaigns`` and ``/sb/adGroups`` answer ``403
    Endpoint has been deprecated. Please use corresponding /sb/v4 endpoint``.
    The rest of the 3.0 routes still answer. Use :doc:`../sb_v4` for campaigns
    and ad groups.

Sponsored Brands version 3.0, fourteen resources. Ad groups and campaigns live
here only as reference: they are closed and point to 4.0.

.. list-table::
    :header-rows: 1
    :widths: 62 38

    * - Page
      - Module
    * - :doc:`Campaigns (deprecated) <sb/campaigns>`
      - ``ad_api.api.sb.Campaigns``
    * - :doc:`Ad Groups (deprecated) <sb/ad_groups>`
      - ``ad_api.api.sb.AdGroups``
    * - :doc:`Keywords <sb/keywords>`
      - ``ad_api.api.sb.Keywords``
    * - :doc:`Negative Keywords <sb/negative_keywords>`
      - ``ad_api.api.sb.NegativeKeywords``
    * - :doc:`Product Targeting <sb/product_targeting>`
      - ``ad_api.api.sb.Targets``
    * - :doc:`Negative Product Targeting <sb/negative_product_targeting>`
      - ``ad_api.api.sb.NegativeTargets``
    * - :doc:`Targeting Recommendations <sb/targeting_recommendations>`
      - ``ad_api.api.sb.TargetsRecommendations``
    * - :doc:`Bid Recommendations <sb/bid_recommendations>`
      - ``ad_api.api.sb.BidRecommendations``
    * - :doc:`Keyword Recommendations <sb/keywords_recommendations>`
      - ``ad_api.api.sb.KeywordsRecommendations``
    * - :doc:`Stores <sb/stores>`
      - ``ad_api.api.sb.Stores``
    * - :doc:`Landing Page Asins <sb/landing_page_asins>`
      - ``ad_api.api.sb.PageAsins``
    * - :doc:`Media <sb/media>`
      - ``ad_api.api.sb.Media``
    * - :doc:`Brands <sb/brands>`
      - ``ad_api.api.sb.Brands``
    * - :doc:`Benchmarks <sb/benchmarks>`
      - ``ad_api.api.sb.Benchmarks``
    * - :doc:`Reports <sb/reports>`
      - ``ad_api.api.sb.Reports``
    * - :doc:`Themes <sb/themes>`
      - ``ad_api.api.sb.Themes``

.. toctree::
    :maxdepth: 1
    :hidden:

    sb/campaigns
    sb/ad_groups
    sb/keywords
    sb/negative_keywords
    sb/product_targeting
    sb/negative_product_targeting
    sb/targeting_recommendations
    sb/bid_recommendations
    sb/keywords_recommendations
    sb/stores
    sb/landing_page_asins
    sb/media
    sb/brands
    sb/benchmarks
    sb/reports
    sb/themes
