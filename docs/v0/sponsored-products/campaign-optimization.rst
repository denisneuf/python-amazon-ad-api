Campaign Optimization
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.CampaignOptimization``

.. autoclass:: ad_api.api.sp.CampaignOptimization
   :noindex:
   :no-members:

.. _sp3-campopt_create:

create_optimization_rule
------------------------

POST /sp/rules/campaignOptimization -- CreateOptimizationRule

.. automethod:: ad_api.api.sp.CampaignOptimization.create_budget_campaign_optimization
   :noindex:

.. _sp3-campopt_update:

edit_optimization_rule
----------------------

PUT /sp/rules/campaignOptimization -- UpdateOptimizationRule

.. automethod:: ad_api.api.sp.CampaignOptimization.edit_budget_campaign_optimization
   :noindex:

.. _sp3-campopt_eligibility:

list_campaigns_optimization_eligibility
---------------------------------------

POST /sp/rules/campaignOptimization/eligibility -- GetOptimizationRuleEligibility

.. automethod:: ad_api.api.sp.CampaignOptimization.list_campaigns_optimization_eligibility
   :noindex:

.. _sp3-campopt_state:

get_rule_notification
---------------------

POST /sp/rules/campaignOptimization/state -- GetRuleNotification

.. automethod:: ad_api.api.sp.CampaignOptimization.get_state_budget_campaign_optimization
   :noindex:

.. _sp3-campopt_delete:

delete_optimization_rule
------------------------

DELETE /sp/rules/campaignOptimization/{campaignOptimizationId} -- DeleteCampaignOptimizationRule

.. automethod:: ad_api.api.sp.CampaignOptimization.delete_budget_campaign_optimization
   :noindex:

.. _sp3-campopt_get:

get_optimization_rule
---------------------

GET /sp/rules/campaignOptimization/{campaignOptimizationId} -- GetCampaignOptimizationRule

.. automethod:: ad_api.api.sp.CampaignOptimization.get_budget_campaign_optimization
   :noindex: