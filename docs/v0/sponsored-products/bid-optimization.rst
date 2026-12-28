Bid Optimization Rules
======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.ScheduleBasedBidOptimizationRules``

.. autoclass:: ad_api.api.sp.ScheduleBasedBidOptimizationRules
   :noindex:
   :no-members:

.. _sp3-bidopt_associate:

associate_optimization_rules_with_campaign
------------------------------------------

POST /sp/campaigns/{campaignId}/optimizationRules -- AssociateOptimizationRulesToCampaign

.. automethod:: ad_api.api.sp.ScheduleBasedBidOptimizationRules.associate_optimization_rules_with_campaign
   :noindex:

.. _sp3-bidopt_create:

create_optimization_rules
-------------------------

POST /sp/rules/optimization -- CreateOptimizationRules

.. automethod:: ad_api.api.sp.ScheduleBasedBidOptimizationRules.create_optimization_rules
   :noindex:

.. _sp3-bidopt_update:

update_optimization_rules
-------------------------

PUT /sp/rules/optimization -- UpdateOptimizationRules

.. automethod:: ad_api.api.sp.ScheduleBasedBidOptimizationRules.update_optimization_rules
   :noindex:

.. _sp3-bidopt_search:

search_optimization_rules
-------------------------

POST /sp/rules/optimization/search -- SearchOptimizationRules

.. automethod:: ad_api.api.sp.ScheduleBasedBidOptimizationRules.searches_optimization_rules
   :noindex: