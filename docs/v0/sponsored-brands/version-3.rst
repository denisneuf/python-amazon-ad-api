.. rst-class:: hide-me

Version 3
=========

.. rubric:: Sponsored Brands campaign management (version 3)
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/3-0/openapi.yaml

Sponsored Brands campaign management (version 3)

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Bid Recommendations <bid-recommendations>`
     - ``get_bid_recommendations``.
     - ``ad_api.api.sb.BidRecommendations``
   * - :doc:`Brands <brands>`
     - ``list_brands``.
     - ``ad_api.api.sb.Brands``
   * - :doc:`Budget Rules Recommendations <budget-rules-recommendations>`
     - ``get_budget_rules_recommendations``.
     - ``ad_api.api.sb.BudgetRules``
   * - :doc:`Keyword Recommendations <keyword-recommendations>`
     - ``get_keyword_recommendations``.
     - ``ad_api.api.sb.KeywordsRecommendations``
   * - :doc:`Keywords <keywords>`
     - ``list_keywords``, ``create_keywords``, ``edit_keywords``,
       ``get_keyword``, ``archive_keyword``.
     - ``ad_api.api.sb.Keywords``
   * - :doc:`Landing Page ASINs <landing-page-asins>`
     - ``list_landing_page_asins``.
     - ``ad_api.api.sb.PageAsins``
   * - :doc:`Media <media>`
     - ``create_media``, ``complete_media``, ``describe_media``.
     - ``ad_api.api.sb.Media``
   * - :doc:`Moderation <moderation>`
     - ``get_campaign_moderation``.
     - not implemented
   * - :doc:`Negative Keywords <negative-keywords>`
     - ``list_negative_keywords``, ``create_negative_keywords``,
       ``edit_negative_keywords``, ``get_negative_keyword``,
       ``archive_negative_keyword``.
     - ``ad_api.api.sb.NegativeKeywords``
   * - :doc:`Negative Product Targeting <negative-product-targeting>`
     - ``list_negative_targets``, ``create_negative_targets``,
       ``update_negative_targets``, ``get_negative_target``,
       ``archive_negative_target``.
     - ``ad_api.api.sb.NegativeTargets``
   * - :doc:`Product Targeting <product-targeting>`
     - ``list_targets``, ``create_targets``, ``update_targets``,
       ``get_target``, ``archive_target``.
     - ``ad_api.api.sb.Targets``
   * - :doc:`Reports <reports>`
     - ``post_report``, ``get_report``, ``download_report``.
     - ``ad_api.api.sb.Reports``
   * - :doc:`Stores <stores>`
     - ``list_assets``, ``create_asset``.
     - ``ad_api.api.sb.Stores``
   * - :doc:`Targeting Recommendations <targeting-recommendations>`
     - ``list_products_targets``, ``list_category_targets``,
       ``list_brand_targets``.
     - ``ad_api.api.sb.TargetsRecommendations``
   * - :doc:`Theme Targets <theme-targets>`
     - ``list_themes``, ``create_themes``, ``update_themes``.
     - ``ad_api.api.sb.Themes``

.. toctree::
   :hidden:
   :maxdepth: 2

   Bid Recommendations <bid-recommendations>
   Brands <brands>
   Budget Rules Recommendations <budget-rules-recommendations>
   Keyword Recommendations <keyword-recommendations>
   Keywords <keywords>
   Landing Page ASINs <landing-page-asins>
   Media <media>
   Moderation <moderation>
   Negative Keywords <negative-keywords>
   Negative Product Targeting <negative-product-targeting>
   Product Targeting <product-targeting>
   Reports <reports>
   Stores <stores>
   Targeting Recommendations <targeting-recommendations>
   Theme Targets <theme-targets>