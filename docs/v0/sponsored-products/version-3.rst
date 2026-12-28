.. rst-class:: hide-me

Version 3
=========

.. rubric:: Sponsored Products campaign management
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json

Sponsored Products v3 API (current version). All operations use ``Amazon-Advertising-API-Scope`` for profile identification and ``Amazon-Advertising-API-ClientId`` for client identification.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Ad Groups <ad-groups>`
     - ``create_ad_groups``, ``edit_ad_groups``, ``delete_ad_groups``,
       ``list_ad_groups``.
     - ``ad_api.api.sp.AdGroupsV3``
   * - :doc:`Budget Recommendations <budget-recommendations>`
     - ``list_campaigns_budget_recommendations``.
     - ``ad_api.api.sp.BudgetRecommendations``
   * - :doc:`Budget Rules <budget-rules>`
     - ``list_budget_rules``, ``create_budget_rules``,
       ``edit_budget_rules``, ``get_budget_rule``,
       ``get_campaigns_associated_with_budget_rule``,
       ``associate_budget_rules``, ``disassociate_budget_rules``,
       ``list_campaign_budget_rules``, ``create_campaign_budget_rules``,
       ``delete_campaign_budget_rule``.
     - ``ad_api.api.sp.BudgetRules``
   * - :doc:`Budget Rules Recommendations <budget-rules-recommendations>`
     - ``list_campaigns_budget_rules_recommendations``,
       ``list_rule_events``.
     - ``ad_api.api.sp.BudgetRulesRecommendations``
   * - :doc:`Budget Usage <budget-usage>`
     - ``list_campaigns_budget_usage``.
     - ``ad_api.api.sp.CampaignsBudgetUsage``
   * - :doc:`Campaign Negative Keywords <campaign-negative-keywords>`
     - ``create_campaign_negative_keywords``,
       ``edit_campaign_negative_keywords``,
       ``delete_campaign_negative_keyword``,
       ``list_campaign_negative_keywords``.
     - ``ad_api.api.sp.CampaignNegativeKeywordsV3``
   * - :doc:`Campaign Negative Targets <campaign-negative-targets>`
     - ``create_campaign_negative_targets``,
       ``edit_negative_product_targets``,
       ``delete_campaign_negative_targets``,
       ``list_campaign_negative_targets``.
     - ``ad_api.api.sp.CampaignNegativeTargets``
   * - :doc:`Campaign Optimization Rules <campaign-optimization>`
     - ``create_optimization_rule``, ``edit_optimization_rule``,
       ``list_campaigns_optimization_eligibility``,
       ``get_rule_notification``, ``delete_optimization_rule``,
       ``get_optimization_rule``.
     - ``ad_api.api.sp.CampaignOptimization``
   * - :doc:`Campaigns <campaigns>`
     - ``create_campaigns``, ``edit_campaigns``, ``delete_campaigns``,
       ``list_campaigns``.
     - ``ad_api.api.sp.CampaignsV3``
   * - :doc:`Consolidated Campaign Recommendations <campaign-recommendations>`
     - ``list_campaigns_recommendations``,
       ``fetch_campaigns_recommendations``.
     - ``ad_api.api.sp.CampaignsRecommendations``
   * - :doc:`Initial Budget Recommendation <initial-budget-recommendation>`
     - ``initial_campaign_budget_recommendation``.
     - ``ad_api.api.sp.InitialBudgetRecommendation``
   * - :doc:`Keyword Group Recommendations <keyword-group-recommendations>`
     - ``get_keyword_group_recommendations``.
     - ``ad_api.api.sp.KeywordGroupsRecommendations``
   * - :doc:`Keywords <keywords>`
     - ``create_keyword``, ``edit_keyword``, ``delete_keywords``,
       ``list_keywords``.
     - ``ad_api.api.sp.KeywordsV3``
   * - :doc:`Multi-Country Recommendations <global-recommendations>`
     - Multi Country Theme-based bid recommendations, Keyword Targets.
     - ``ad_api.api.sp.GlobalRecommendations``
   * - :doc:`Negative Keywords <negative-keywords>`
     - ``create_negative_keyword``, ``edit_negative_keyword``,
       ``delete_negative_keywords``, ``list_negative_keywords``.
     - ``ad_api.api.sp.NegativeKeywordsV3``
   * - :doc:`Negative Targets <negative-targets>`
     - Negative targeting clauses, Product Targeting.
     - ``ad_api.api.sp.NegativeTargetsV3``
   * - :doc:`Optimization Rules <bid-optimization>`
     - ``associate_optimization_rules_with_campaign``,
       ``create_optimization_rules``, ``update_optimization_rules``,
       ``search_optimization_rules``.
     - ``ad_api.api.sp.ScheduleBasedBidOptimizationRules``
   * - :doc:`Product Ads <product-ads>`
     - ``create_product_ads``, ``edit_product_ads``,
       ``delete_product_ads``, ``list_product_ads``.
     - ``ad_api.api.sp.ProductAdsV3``
   * - :doc:`Product Recommendations <product-recommendations>`
     - ``list_products_recommendations``.
     - ``ad_api.api.sp.ProductRecommendations``
   * - :doc:`Product Targeting <targets>`
     - Targeting clauses, Product Targeting.
     - ``ad_api.api.sp.TargetsV3``
   * - :doc:`Ranked Keyword Recommendations <ranked-keywords>`
     - ``list_ranked_keywords_recommendations``.
     - ``ad_api.api.sp.RankedKeywordsRecommendations``
   * - :doc:`Target Promotion Groups <target-promotion-groups>`
     - ``create_target_promotion_groups``,
       ``list_target_promotion_groups``,
       ``get_target_promotion_groups_recommendations``,
       ``create_target_promotion_group_targets``,
       ``list_target_promotion_group_targets``.
     - ``ad_api.api.sp.TargetPromotionGroups``
   * - :doc:`Theme-based Bid Recommendations <bid-recommendations>`
     - ``get_bid_recommendations``.
     - ``ad_api.api.sp.BidRecommendationsV3``

.. toctree::
   :hidden:
   :maxdepth: 2

   Ad Groups <ad-groups>
   Budget Recommendations <budget-recommendations>
   Budget Rules <budget-rules>
   Budget Rules Recommendations <budget-rules-recommendations>
   Budget Usage <budget-usage>
   Campaign Negative Keywords <campaign-negative-keywords>
   Campaign Negative Targets <campaign-negative-targets>
   Campaign Optimization Rules <campaign-optimization>
   Campaigns <campaigns>
   Consolidated Campaign Recommendations <campaign-recommendations>
   Initial Budget Recommendation <initial-budget-recommendation>
   Keyword Group Recommendations <keyword-group-recommendations>
   Keywords <keywords>
   Multi-Country Recommendations <global-recommendations>
   Negative Keywords <negative-keywords>
   Negative Targets <negative-targets>
   Optimization Rules <bid-optimization>
   Product Ads <product-ads>
   Product Recommendations <product-recommendations>
   Product Targeting <targets>
   Ranked Keyword Recommendations <ranked-keywords>
   Target Promotion Groups <target-promotion-groups>
   Theme-based Bid Recommendations <bid-recommendations>
