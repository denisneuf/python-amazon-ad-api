.. rst-class:: hide-me

Version 4
=========

.. rubric:: Sponsored Brands campaign management
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json

Sponsored Brands v4 API for multi-ad-group campaigns. All operations use ``Amazon-Advertising-API-Scope`` for profile identification and ``Amazon-Advertising-API-ClientId`` for client identification.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Ad groups <ad-groups>`
     - ``create_ad_groups``, ``edit_ad_groups``, ``list_ad_groups``,
       ``delete_ad_groups``.
     - ``ad_api.api.sb.ad_groups_v4.AdGroupsV4``
   * - :doc:`Ad creatives <ad-creatives>`
     - ``create_video_ad_creative``,
       ``create_new_version_product_collection_extended_ad_creative``,
       ``create_new_version_video_ad_creative``,
       ``create_new_version_product_collection_ad_creative``,
       ``create_new_version_store_spotlight_ad_creative``,
       ``list_ad_creatives``.
     - ``ad_api.api.sb.ad_creatives_v4.AdCreativesV4``
   * - :doc:`Ad Migrations <ad-migrations>`
     - ``list_migrations``.
     - ``ad_api.api.sb.migration.Migration``
   * - :doc:`Ads <ads>`
     - ``create_auto_collection_ads``, ``create_manual_collection_ads``,
       ``create_brand_video_ads``,
       ``create_product_collection_extended_ads``, ``create_video_ads``,
       ``create_product_collection_ads``,
       ``create_store_spotlight_ads``, ``update_ads``,
       ``create_auto_collection_ad_creative``,
       ``create_manual_collection_ad_creative``, ``list_ads``,
       ``delete_ads``.
     - ``ad_api.api.sb.ads_v4.AdsV4``
   * - :doc:`Budget rules <budget-rules>`
     - ``create_budget_rules``, ``update_budget_rules``,
       ``list_budget_rules``, ``get_budget_rule``,
       ``associate_budget_rules``, ``list_campaign_rules``,
       ``list_rule_campaigns``, ``disassociate_budget_rule``.
     - ``ad_api.api.sb.budget_rules.BudgetRules``
   * - :doc:`Budget usage <budget-usage>`
     - ``get_budget_usage``.
     - ``ad_api.api.sb.budget_rules.BudgetRules``
   * - :doc:`Campaigns <campaigns>`
     - ``create_campaigns``, ``edit_campaigns``, ``list_campaigns``,
       ``delete_campaigns``.
     - ``ad_api.api.sb.campaigns_v4.CampaignsV4``
   * - :doc:`Forecasts <forecast>`
     - ``list_forecast``.
     - ``ad_api.api.sb.forecast.Forecast``
   * - :doc:`Insights <insights>`
     - ``get_campaign_insights``.
     - ``ad_api.api.sb.campaigns_v4.CampaignsV4``
   * - :doc:`Optimization rules <optimization-rules>`
     - ``create_optimization_rules``, ``update_optimization_rules``,
       ``associate_optimization_rules``, ``list_optimization_rules``,
       ``disassociate_optimization_rules``.
     - ``ad_api.api.sb.optimization_rules.OptimizationRules``
   * - :doc:`Product targeting categories <product-targeting-categories>`
     - ``list_categories``, ``get_product_count``, ``list_refinements``.
     - ``ad_api.api.sb.targeting_categories.TargetingCategories``
   * - :doc:`Recommendations <recommendations_v4>`
     - ``list_negative_brand_recommendations``,
       ``get_optimization_recommendation``, ``list_recommendations``,
       ``get_budget_recommendations``.
     - ``ad_api.api.sb.targeting_categories.TargetingCategories``,
       ``ad_api.api.sb.optimization_rules.OptimizationRules``,
       ``ad_api.api.sb.recommendations.Recommendations``,
       ``ad_api.api.sb.budget_rules.BudgetRules``
   * - :doc:`V3 Campaign Migration <v3-campaign-migration>`
     - ``start_migration_job``, ``migration_job_results``,
       ``migration_job_status``, ``overall_migration_results``.
     - ``ad_api.api.sb.migration.Migration``

.. toctree::
   :hidden:
   :maxdepth: 3
   :caption: Contents

   ad-groups
   ad-creatives
   ad-migrations
   ads
   budget-rules
   budget-usage
   campaigns
   forecast
   insights
   optimization-rules
   product-targeting-categories
   recommendations_v4
   v3-campaign-migration