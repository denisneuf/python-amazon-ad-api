Sponsored Display
=================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-display/3-0/openapi
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-display/3-0/openapi.yaml
    * - **Class**
      - ``ad_api.api.sd.campaigns.Campaigns``,
        ``ad_api.api.sd.ad_groups.AdGroups``,
        ``ad_api.api.sd.product_ads.ProductAds``,
        ``ad_api.api.sd.product_targeting.Targets``,
        ``ad_api.api.sd.targeting_recommendations.TargetsRecommendations``,
        ``ad_api.api.sd.bid_recommendations.BidRecommendations``,
        ``ad_api.api.sd.recommendations.Recommendations``,
        ``ad_api.api.sd.negative_product_targeting.NegativeTargets``,
        ``ad_api.api.sd.creatives.Creatives``,
        ``ad_api.api.sd.brand_safety.BrandSafety``,
        ``ad_api.api.sd.reports.Reports``,
        ``ad_api.api.sd.snapshots.Snapshots``,
        ``ad_api.api.sd.forecast.Forecast``,
        ``ad_api.api.sd.optimization_rules.OptimizationRules``,
        ``ad_api.api.sd.budget_rules.BudgetRules``,
        ``ad_api.api.sd.campaigns_budget_usage.CampaignsBudgetUsage``,
        ``ad_api.api.sd.locations.Locations``

Sponsored Display operations organized by functional area.

.. _sd-campaigns:

Campaigns
---------

.. autoclass:: ad_api.api.sd.campaigns.Campaigns
   :noindex:
   :no-members:

.. _sd-list-campaigns:

list_campaigns
~~~~~~~~~~~~~~

GET /sd/campaigns -- listCampaigns

.. automethod:: ad_api.api.sd.campaigns.Campaigns.list_campaigns
   :noindex:

.. _sd-edit-campaigns:

edit_campaigns
~~~~~~~~~~~~~~

PUT /sd/campaigns -- updateCampaigns

.. automethod:: ad_api.api.sd.campaigns.Campaigns.edit_campaigns
   :noindex:

.. _sd-create-campaigns:

create_campaigns
~~~~~~~~~~~~~~~~

POST /sd/campaigns -- createCampaigns

.. automethod:: ad_api.api.sd.campaigns.Campaigns.create_campaigns
   :noindex:

.. _sd-get-campaign:

get_campaign
~~~~~~~~~~~~

GET /sd/campaigns/{campaignId} -- getCampaign

.. automethod:: ad_api.api.sd.campaigns.Campaigns.get_campaign
   :noindex:

.. _sd-delete-campaign:

delete_campaign
~~~~~~~~~~~~~~~

DELETE /sd/campaigns/{campaignId} -- archiveCampaign

.. automethod:: ad_api.api.sd.campaigns.Campaigns.delete_campaign
   :noindex:

.. _sd-list-campaigns-extended:

list_campaigns_extended
~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/campaigns/extended -- listCampaignsEx

.. automethod:: ad_api.api.sd.campaigns.Campaigns.list_campaigns_extended
   :noindex:

.. _sd-get-campaign-extended:

get_campaign_extended
~~~~~~~~~~~~~~~~~~~~~

GET /sd/campaigns/extended/{campaignId} -- getCampaignResponseEx

.. automethod:: ad_api.api.sd.campaigns.Campaigns.get_campaign_extended
   :noindex:

.. _sd-ad-groups:

Ad Groups
---------

.. autoclass:: ad_api.api.sd.ad_groups.AdGroups
   :noindex:
   :no-members:

.. _sd-list-ad-groups:

list_ad_groups
~~~~~~~~~~~~~~

GET /sd/adGroups -- listAdGroups

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.list_ad_groups
   :noindex:

.. _sd-edit-ad-groups:

edit_ad_groups
~~~~~~~~~~~~~~

PUT /sd/adGroups -- updateAdGroups

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.edit_ad_groups
   :noindex:

.. _sd-create-ad-groups:

create_ad_groups
~~~~~~~~~~~~~~~~

POST /sd/adGroups -- createAdGroups

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.create_ad_groups
   :noindex:

.. _sd-get-ad-group:

get_ad_group
~~~~~~~~~~~~

GET /sd/adGroups/{adGroupId} -- getAdGroup

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.get_ad_group
   :noindex:

.. _sd-delete-ad-group:

delete_ad_group
~~~~~~~~~~~~~~~

DELETE /sd/adGroups/{adGroupId} -- archiveAdGroup

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.delete_ad_group
   :noindex:

.. _sd-list-ad-groups-extended:

list_ad_groups_extended
~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/adGroups/extended -- listAdGroupsEx

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.list_ad_groups_extended
   :noindex:

.. _sd-get-ad-group-extended:

get_ad_group_extended
~~~~~~~~~~~~~~~~~~~~~

GET /sd/adGroups/extended/{adGroupId} -- getAdGroupResponseEx

.. automethod:: ad_api.api.sd.ad_groups.AdGroups.get_ad_group_extended
   :noindex:

.. _sd-product-ads:

Product Ads
-----------

.. autoclass:: ad_api.api.sd.product_ads.ProductAds
   :noindex:
   :no-members:

.. _sd-list-product-ads:

list_product_ads
~~~~~~~~~~~~~~~~

GET /sd/productAds -- listProductAds

.. automethod:: ad_api.api.sd.product_ads.ProductAds.list_product_ads
   :noindex:

.. _sd-edit-product-ads:

edit_product_ads
~~~~~~~~~~~~~~~~

PUT /sd/productAds -- updateProductAds

.. automethod:: ad_api.api.sd.product_ads.ProductAds.edit_product_ads
   :noindex:

.. _sd-create-product-ads:

create_product_ads
~~~~~~~~~~~~~~~~~~

POST /sd/productAds -- createProductAds

.. automethod:: ad_api.api.sd.product_ads.ProductAds.create_product_ads
   :noindex:

.. _sd-get-product-ad:

get_product_ad
~~~~~~~~~~~~~~

GET /sd/productAds/{adId} -- getProductAd

.. automethod:: ad_api.api.sd.product_ads.ProductAds.get_product_ad
   :noindex:

.. _sd-delete-product-ad:

delete_product_ad
~~~~~~~~~~~~~~~~~

DELETE /sd/productAds/{adId} -- archiveProductAd

.. automethod:: ad_api.api.sd.product_ads.ProductAds.delete_product_ad
   :noindex:

.. _sd-list-product-ads-extended:

list_product_ads_extended
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/productAds/extended -- listProductAdsEx

.. automethod:: ad_api.api.sd.product_ads.ProductAds.list_product_ads_extended
   :noindex:

.. _sd-get-product-ad-extended:

get_product_ad_extended
~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/productAds/extended/{adId} -- getProductAdResponseEx

.. automethod:: ad_api.api.sd.product_ads.ProductAds.get_product_ad_extended
   :noindex:

.. _sd-targeting:

Targeting
---------

.. autoclass:: ad_api.api.sd.product_targeting.Targets
   :noindex:
   :no-members:

.. _sd-list-products-targets:

list_products_targets
~~~~~~~~~~~~~~~~~~~~~

GET /sd/targets -- listTargetingClauses

.. automethod:: ad_api.api.sd.product_targeting.Targets.list_products_targets
   :noindex:

.. _sd-edit-products-targets:

edit_products_targets
~~~~~~~~~~~~~~~~~~~~~

PUT /sd/targets -- updateTargetingClauses

.. automethod:: ad_api.api.sd.product_targeting.Targets.edit_products_targets
   :noindex:

.. _sd-create-products-targets:

create_products_targets
~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/targets -- createTargetingClauses

.. automethod:: ad_api.api.sd.product_targeting.Targets.create_products_targets
   :noindex:

.. _sd-get-products-target:

get_products_target
~~~~~~~~~~~~~~~~~~~

GET /sd/targets/{targetId} -- getTargets

.. automethod:: ad_api.api.sd.product_targeting.Targets.get_products_target
   :noindex:

.. _sd-delete-products-target:

delete_products_target
~~~~~~~~~~~~~~~~~~~~~~

DELETE /sd/targets/{targetId} -- archiveTargetingClause

.. automethod:: ad_api.api.sd.product_targeting.Targets.delete_products_target
   :noindex:

.. _sd-list-products-targets-extended:

list_products_targets_extended
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/targets/extended -- listTargetingClausesEx

.. automethod:: ad_api.api.sd.product_targeting.Targets.list_products_targets_extended
   :noindex:

.. _sd-get-products-target-extended:

get_products_target_extended
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/targets/extended/{targetId} -- getTargetsEx

.. automethod:: ad_api.api.sd.product_targeting.Targets.get_products_target_extended
   :noindex:

.. _sd-targeting-recommendations:

Targeting Recommendations
-------------------------

.. autoclass:: ad_api.api.sd.targeting_recommendations.TargetsRecommendations
   :noindex:
   :no-members:

.. _sd-list-targets-recommendations:

list_targets_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/targets/recommendations -- getTargetRecommendations

.. automethod:: ad_api.api.sd.targeting_recommendations.TargetsRecommendations.list_targets_recommendations
   :noindex:

.. _sd-bid-recommendations:

Bid Recommendations
-------------------

.. autoclass:: ad_api.api.sd.bid_recommendations.BidRecommendations
   :noindex:
   :no-members:

.. _sd-list-targets-bid-recommendations:

list_targets_bid_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/targets/bid/recommendations -- getTargetBidRecommendations

.. automethod:: ad_api.api.sd.bid_recommendations.BidRecommendations.list_targets_bid_recommendations
   :noindex:

.. _sd-headline-recommendations:

Headline Recommendations
------------------------

.. autoclass:: ad_api.api.sd.recommendations.Recommendations
   :noindex:
   :no-members:

.. _sd-list-headline-recommendations:

list_headline_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/recommendations/creative/headline -- getHeadlineRecommendationsForSD

.. automethod:: ad_api.api.sd.recommendations.Recommendations.list_headline_recommendations
   :noindex:

.. _sd-budget-recommendations:

Budget Recommendations
----------------------

.. autoclass:: ad_api.api.sd.campaigns.Campaigns
   :noindex:
   :no-members:

.. _sd-budget-recommendations-method:

budget_recommendations
~~~~~~~~~~~~~~~~~~~~~~

POST /sd/campaigns/budgetRecommendations -- getSDBudgetRecommendations

The class calls POST /sd/campaigns/{campaignId}/budgetRecommendations; the contract declares the route without the campaignId segment, as above.

.. automethod:: ad_api.api.sd.campaigns.Campaigns.budget_recommendations
   :noindex:

.. _sd-negative-targeting:

Negative Targeting
------------------

.. autoclass:: ad_api.api.sd.negative_product_targeting.NegativeTargets
   :noindex:
   :no-members:

.. _sd-list-negative-targets:

list_negative_targets
~~~~~~~~~~~~~~~~~~~~~

GET /sd/negativeTargets -- listNegativeTargetingClauses

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.list_negative_targets
   :noindex:

.. _sd-edit-negative-targets:

edit_negative_targets
~~~~~~~~~~~~~~~~~~~~~

PUT /sd/negativeTargets -- updateNegativeTargetingClauses

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.edit_negative_targets
   :noindex:

.. _sd-create-negative-targets:

create_negative_targets
~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/negativeTargets -- createNegativeTargetingClauses

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.create_negative_targets
   :noindex:

.. _sd-get-negative-target:

get_negative_target
~~~~~~~~~~~~~~~~~~~

GET /sd/negativeTargets/{negativeTargetId} -- getNegativeTargets

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.get_negative_target
   :noindex:

.. _sd-delete-negative-targets:

delete_negative_targets
~~~~~~~~~~~~~~~~~~~~~~~

DELETE /sd/negativeTargets/{negativeTargetId} -- archiveNegativeTargetingClause

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.delete_negative_targets
   :noindex:

.. _sd-list-negative-targets-extended:

list_negative_targets_extended
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/negativeTargets/extended -- listNegativeTargetingClausesEx

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.list_negative_targets_extended
   :noindex:

.. _sd-get-negative-target-extended:

get_negative_target_extended
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/negativeTargets/extended/{negativeTargetId} -- getNegativeTargetsEx

.. automethod:: ad_api.api.sd.negative_product_targeting.NegativeTargets.get_negative_target_extended
   :noindex:

.. _sd-creatives:

Creatives
---------

.. autoclass:: ad_api.api.sd.creatives.Creatives
   :noindex:
   :no-members:

.. _sd-list-creatives:

list_creatives
~~~~~~~~~~~~~~

GET /sd/creatives -- listCreatives

.. automethod:: ad_api.api.sd.creatives.Creatives.list_creatives
   :noindex:

.. _sd-edit-creatives:

edit_creatives
~~~~~~~~~~~~~~

PUT /sd/creatives -- updateCreatives

.. automethod:: ad_api.api.sd.creatives.Creatives.edit_creatives
   :noindex:

.. _sd-create-creatives:

create_creatives
~~~~~~~~~~~~~~~~

POST /sd/creatives -- createCreatives

.. automethod:: ad_api.api.sd.creatives.Creatives.create_creatives
   :noindex:

.. _sd-show-creative-preview:

show_creative_preview
~~~~~~~~~~~~~~~~~~~~~

POST /sd/creatives/preview -- postCreativePreview

.. automethod:: ad_api.api.sd.creatives.Creatives.show_creative_preview
   :noindex:

.. _sd-list-moderation-creatives:

list_moderation_creatives
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/moderation/creatives -- listCreativeModerations

.. automethod:: ad_api.api.sd.creatives.Creatives.list_moderation_creatives
   :noindex:

.. _sd-brand-safety:

Brand Safety List
-----------------

.. autoclass:: ad_api.api.sd.brand_safety.BrandSafety
   :noindex:
   :no-members:

.. _sd-list-brand-safety:

list_brand_safety
~~~~~~~~~~~~~~~~~

GET /sd/brandSafety/deny -- listDomains

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.list_brand_safety
   :noindex:

.. _sd-post-brand-safety:

post_brand_safety
~~~~~~~~~~~~~~~~~

POST /sd/brandSafety/deny -- createBrandSafetyDenyListDomains

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.post_brand_safety
   :noindex:

.. _sd-delete-brand-safety:

delete_brand_safety
~~~~~~~~~~~~~~~~~~~

DELETE /sd/brandSafety/deny -- deleteBrandSafetyDenyList

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.delete_brand_safety
   :noindex:

.. _sd-get-result-brand-safety-request:

get_result_brand_safety_request
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/brandSafety/{requestId}/results -- getRequestResults

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.get_result_brand_safety_request
   :noindex:

.. _sd-get-status-brand-safety-request:

get_status_brand_safety_request
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/brandSafety/{requestId}/status -- getRequestStatus

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.get_status_brand_safety_request
   :noindex:

.. _sd-list-brand-safety-requests-history:

list_brand_safety_requests_history
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/brandSafety/status -- listRequestStatus

.. automethod:: ad_api.api.sd.brand_safety.BrandSafety.list_brand_safety_requests_history
   :noindex:

.. _sd-reports:

Reports
-------

.. autoclass:: ad_api.api.sd.reports.Reports
   :noindex:
   :no-members:

.. _sd-get-report:

get_report
~~~~~~~~~~

GET /v2/reports/{reportId} -- getReportStatus

.. automethod:: ad_api.api.sd.reports.Reports.get_report
   :noindex:

.. _sd-post-report:

post_report
~~~~~~~~~~~

POST /sd/{recordType}/report -- requestReport

.. automethod:: ad_api.api.sd.reports.Reports.post_report
   :noindex:

.. _sd-download-report:

download_report
~~~~~~~~~~~~~~~

Helper method to download a previously requested report. Not part of the official Amazon Advertising API; the 3.0 contract declares GET /v2/reports/{reportId}/download -- downloadReport, which this helper does not wrap as an official operation.

.. automethod:: ad_api.api.sd.reports.Reports.download_report
   :noindex:

.. _sd-snapshots:

Snapshots
---------

.. autoclass:: ad_api.api.sd.snapshots.Snapshots
   :noindex:
   :no-members:

.. _sd-post-snapshot:

post_snapshot
~~~~~~~~~~~~~

POST /sd/{recordType}/snapshot -- createSnapshot

.. automethod:: ad_api.api.sd.snapshots.Snapshots.post_snapshot
   :noindex:

.. _sd-get-snapshot:

get_snapshot
~~~~~~~~~~~~

GET /sd/snapshots/{snapshotId} -- getSnapshot

.. automethod:: ad_api.api.sd.snapshots.Snapshots.get_snapshot
   :noindex:

.. _sd-download-snapshot:

download_snapshot
~~~~~~~~~~~~~~~~~

Helper method to download a previously requested snapshot. Not part of the official Amazon Advertising API; the 3.0 contract declares GET /sd/snapshots/{snapshotId}/download -- downloadSnapshot, which this helper does not wrap as an official operation.

.. automethod:: ad_api.api.sd.snapshots.Snapshots.download_snapshot
   :noindex:

.. _sd-forecasts:

Forecasts
---------

.. autoclass:: ad_api.api.sd.forecast.Forecast
   :noindex:
   :no-members:

.. _sd-list-forecasts:

list_forecasts
~~~~~~~~~~~~~~

POST /sd/forecasts -- createSDForecast

.. automethod:: ad_api.api.sd.forecast.Forecast.list_forecasts
   :noindex:

.. _sd-optimization-rules:

Optimization Rules (beta)
-------------------------

.. autoclass:: ad_api.api.sd.optimization_rules.OptimizationRules
   :noindex:
   :no-members:

.. _sd-list-optimization-rules:

list_optimization_rules
~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/optimizationRules -- listOptimizationRules

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.list_optimization_rules
   :noindex:

.. _sd-update-optimization-rules:

update_optimization_rules
~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /sd/optimizationRules -- updateOptimizationRules

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.update_optimization_rules
   :noindex:

.. _sd-create-optimization-rules:

create_optimization_rules
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/optimizationRules -- createOptimizationRules

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.create_optimization_rules
   :noindex:

.. _sd-get-optimization-rule:

get_optimization_rule
~~~~~~~~~~~~~~~~~~~~~

GET /sd/optimizationRules/{optimizationRuleId}

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.get_optimization_rule
   :noindex:

.. _sd-associate-optimization-rules-with-ad-group:

associate_optimization_rules_with_ad_group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/adGroups/{adGroupId}/optimizationRules -- associateOptimizationRulesWithAdGroup

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.associate_optimization_rules_with_ad_group
   :noindex:

.. _sd-list-optimization-rules-for-ad-group:

list_optimization_rules_for_ad_group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/adGroups/{adGroupId}/optimizationRules

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.list_optimization_rules_for_ad_group
   :noindex:

.. _sd-disassociate-optimization-rules-from-ad-group:

disassociate_optimization_rules_from_ad_group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/adGroups/{adGroupId}/optimizationRules/disassociate -- disassociateOptimizationRulesFromAdGroup

.. automethod:: ad_api.api.sd.optimization_rules.OptimizationRules.disassociate_optimization_rules_from_ad_group
   :noindex:

.. _sd-budget-rules:

Budget Rules
------------

.. autoclass:: ad_api.api.sd.budget_rules.BudgetRules
   :noindex:
   :no-members:

.. _sd-get-budget-rule:

get_budget_rule
~~~~~~~~~~~~~~~

GET /sd/budgetRules/{budgetRuleId} -- GetBudgetRuleByRuleIdForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.get_budget_rule
   :noindex:

.. _sd-create-budget-rules:

create_budget_rules
~~~~~~~~~~~~~~~~~~~

POST /sd/budgetRules -- CreateBudgetRulesForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.create_budget_rules
   :noindex:

.. _sd-list-budget-rules:

list_budget_rules
~~~~~~~~~~~~~~~~~

GET /sd/budgetRules -- GetSDBudgetRulesForAdvertiser

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.list_budget_rules
   :noindex:

.. _sd-edit-budget-rules:

edit_budget_rules
~~~~~~~~~~~~~~~~~

PUT /sd/budgetRules -- UpdateBudgetRulesForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.edit_budget_rules
   :noindex:

.. _sd-get-campaigns-budget-rule:

get_campaigns_budget_rule
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/budgetRules/{budgetRuleId}/campaigns -- GetCampaignsAssociatedWithSDBudgetRule

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.get_campaigns_budget_rule
   :noindex:

.. _sd-delete-budget-rule-campaign:

delete_budget_rule_campaign
~~~~~~~~~~~~~~~~~~~~~~~~~~~

DELETE /sd/campaigns/{campaignId}/budgetRules/{budgetRuleId} -- DisassociateAssociatedBudgetRuleForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.delete_budget_rule_campaign
   :noindex:

.. _sd-create-campaign-budget-rules:

create_campaign_budget_rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/campaigns/{campaignId}/budgetRules -- CreateAssociatedBudgetRulesForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.create_campaign_budget_rules
   :noindex:

.. _sd-get-budget-rules-campaign:

get_budget_rules_campaign
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sd/campaigns/{campaignId}/budgetRules -- ListAssociatedBudgetRulesForSDCampaigns

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.get_budget_rules_campaign
   :noindex:

.. _sd-get-budget-history:

get_budget_history
~~~~~~~~~~~~~~~~~~

Not declared in the 3.0 contract: the class calls GET /sd/campaigns/{campaignId}/budgetRules/budgetHistory, a route the contract does not declare (see the method docstring).

.. automethod:: ad_api.api.sd.budget_rules.BudgetRules.get_budget_history
   :noindex:

.. _sd-budget-usage:

Budget Usage
------------

.. autoclass:: ad_api.api.sd.campaigns_budget_usage.CampaignsBudgetUsage
   :noindex:
   :no-members:

.. _sd-list-campaigns-budget-usage:

list_campaigns_budget_usage
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sd/campaigns/budget/usage -- sdCampaignsBudgetUsage

.. automethod:: ad_api.api.sd.campaigns_budget_usage.CampaignsBudgetUsage.list_campaigns_budget_usage
   :noindex:

.. _sd-locations:

Locations (beta)
----------------

.. autoclass:: ad_api.api.sd.locations.Locations
   :noindex:
   :no-members:

.. _sd-list-locations:

list_locations
~~~~~~~~~~~~~~

GET /sd/locations -- listLocations

.. automethod:: ad_api.api.sd.locations.Locations.list_locations
   :noindex:

.. _sd-create-locations:

create_locations
~~~~~~~~~~~~~~~~

POST /sd/locations -- createLocations

.. automethod:: ad_api.api.sd.locations.Locations.create_locations
   :noindex:

.. _sd-archive-locations:

archive_locations
~~~~~~~~~~~~~~~~~

POST /sd/locations/delete -- archiveLocations

.. automethod:: ad_api.api.sd.locations.Locations.archive_locations
   :noindex:
