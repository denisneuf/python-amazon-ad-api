Budget Rules
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.BudgetRules``

.. autoclass:: ad_api.api.sp.BudgetRules
   :noindex:
   :no-members:

.. _sp3-budgetrules_list:

list_budget_rules
-----------------

GET /sp/budgetRules -- GetSPBudgetRulesForAdvertiser

.. automethod:: ad_api.api.sp.BudgetRules.list_budget_rules
   :noindex:

.. _sp3-budgetrules_create:

create_budget_rules
-------------------

POST /sp/budgetRules -- CreateBudgetRulesForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.create_budget_rules
   :noindex:

.. _sp3-budgetrules_update:

edit_budget_rules
-----------------

PUT /sp/budgetRules -- UpdateBudgetRulesForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.edit_budget_rules
   :noindex:

.. _sp3-budgetrules_get:

get_budget_rule
---------------

GET /sp/budgetRules/{budgetRuleId} -- GetBudgetRuleByRuleIdForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.get_budget_rule
   :noindex:

.. _sp3-budgetrules_get_campaigns:

get_campaigns_associated_with_budget_rule
-----------------------------------------

GET /sp/budgetRules/{budgetRuleId}/campaigns -- GetCampaignsAssociatedWithSPBudgetRule

.. automethod:: ad_api.api.sp.BudgetRules.get_campaigns_budget_rule
   :noindex:

.. _sp3-budgetrules_associate:

associate_budget_rules
----------------------

POST /sp/budgetRulesAssociation -- BulkBudgetRulesAssociationForSP

.. automethod:: ad_api.api.sp.BudgetRules.associate_budget_rules
   :noindex:

.. _sp3-budgetrules_disassociate:

disassociate_budget_rules
-------------------------

POST /sp/budgetRulesAssociation/delete -- BulkBudgetRulesDisAssociationForSP

.. automethod:: ad_api.api.sp.BudgetRules.disassociate_budget_rules
   :noindex:

.. _sp3-budgetrules_campaign_list:

list_campaign_budget_rules
--------------------------

GET /sp/campaigns/{campaignId}/budgetRules -- ListAssociatedBudgetRulesForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.get_budget_rules_campaign
   :noindex:

.. _sp3-budgetrules_campaign_create:

create_campaign_budget_rules
----------------------------

POST /sp/campaigns/{campaignId}/budgetRules -- CreateAssociatedBudgetRulesForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.create_campaign_budget_rules
   :noindex:

.. _sp3-budgetrules_campaign_delete:

delete_campaign_budget_rule
---------------------------

DELETE /sp/campaigns/{campaignId}/budgetRules/{budgetRuleId} -- DisassociateAssociatedBudgetRuleForSPCampaigns

.. automethod:: ad_api.api.sp.BudgetRules.delete_budget_rule_campaign
   :noindex: