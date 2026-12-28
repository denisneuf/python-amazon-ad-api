Recommendations
===============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod#tag/Recommendations
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json
    * - **Class**
      - ``ad_api.api.sb.targeting_categories.TargetingCategories``,
        ``ad_api.api.sb.optimization_rules.OptimizationRules``,
        ``ad_api.api.sb.recommendations.Recommendations``,
        ``ad_api.api.sb.budget_rules.BudgetRules``

.. autoclass:: ad_api.api.sb.targeting_categories.TargetingCategories
   :noindex:
   :no-members:

.. autoclass:: ad_api.api.sb.optimization_rules.OptimizationRules
   :noindex:
   :no-members:

.. autoclass:: ad_api.api.sb.recommendations.Recommendations
   :noindex:
   :no-members:

.. autoclass:: ad_api.api.sb.budget_rules.BudgetRules
   :noindex:
   :no-members:

Recommendations operations.

.. _v4-list-negative-brand-recommendations:

list_negative_brand_recommendations
-----------------------------------

GET /sb/negativeTargets/brands/recommendations -- SBTargetingGetNegativeBrands

Returns negative brand recommendations.

.. automethod:: ad_api.api.sb.targeting_categories.TargetingCategories.list_negative_brand_recommendations
   :noindex:

.. _v4-get-optimization-recommendation:

get_optimization_recommendation
-------------------------------

POST /sb/recommendations/optimization -- SBOptimizationRecommendation

Returns optimization recommendations.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.get_optimization_recommendation
   :noindex:

.. _v4-list-recommendations:

list_recommendations
--------------------

POST /sb/recommendations/creative/headline -- getHeadlineRecommendations

Returns suggested headlines for the products or store pages given.

.. automethod:: ad_api.api.sb.recommendations.Recommendations.list_recommendations
   :noindex:

.. _v4-get-budget-recommendations:

get_budget_recommendations
--------------------------

POST /sb/campaigns/budgetRecommendations -- GetBudgetRecommendations

Returns budget recommendations.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.get_budget_recommendations
   :noindex:
