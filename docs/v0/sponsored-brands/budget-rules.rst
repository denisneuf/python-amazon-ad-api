Budget rules
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod#tag/BudgetRules
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json
    * - **Class**
      - ``ad_api.api.sb.budget_rules.BudgetRules``

.. autoclass:: ad_api.api.sb.budget_rules.BudgetRules
   :noindex:
   :no-members:

Budget recommendations are documented on the Recommendations page and budget usage on the Budget usage page.

.. _v4-create-budget-rules:

create_budget_rules
-------------------

POST /sb/budgetRules -- CreateBudgetRulesForSBCampaigns

Creates budget rules.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.create_budget_rules
   :noindex:

.. _v4-update-budget-rules:

update_budget_rules
-------------------

PUT /sb/budgetRules -- UpdateBudgetRulesForSBCampaigns

Updates budget rules.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.update_budget_rules
   :noindex:

.. _v4-list-budget-rules:

list_budget_rules
-----------------

GET /sb/budgetRules -- GetSBBudgetRulesForAdvertiser

Returns a list of budget rules.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.list_budget_rules
   :noindex:

.. _v4-get-budget-rule:

get_budget_rule
---------------

GET /sb/budgetRules/{budgetRuleId} -- GetBudgetRuleByRuleIdForSBCampaigns

Returns a budget rule.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.get_budget_rule
   :noindex:

.. _v4-associate-budget-rules:

associate_budget_rules
----------------------

POST /sb/campaigns/{campaignId}/budgetRules -- CreateAssociatedBudgetRulesForSBCampaigns

Associates budget rules to campaigns.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.associate_budget_rules
   :noindex:

.. _v4-list-campaign-rules:

list_campaign_rules
-------------------

GET /sb/campaigns/{campaignId}/budgetRules -- ListAssociatedBudgetRulesForSBCampaigns

Returns budget rules associated with a campaign.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.list_campaign_rules
   :noindex:

.. _v4-list-rule-campaigns:

list_rule_campaigns
-------------------

GET /sb/budgetRules/{budgetRuleId}/campaigns -- GetCampaignsAssociatedWithSBBudgetRule

Returns campaigns associated with a budget rule.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.list_rule_campaigns
   :noindex:

.. _v4-disassociate-budget-rule:

disassociate_budget_rule
------------------------

DELETE /sb/campaigns/{campaignId}/budgetRules/{budgetRuleId} -- DisassociateAssociatedBudgetRuleForSBCampaigns

Disassociates a budget rule.

.. automethod:: ad_api.api.sb.budget_rules.BudgetRules.disassociate_budget_rule
   :noindex:
