Sponsored TV
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-tv-open-beta
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredTV_prod_3p.json
    * - **Class**
      - ``ad_api.api.st.ad_groups.AdGroups``,
        ``ad_api.api.st.ads.Ads``,
        ``ad_api.api.st.campaigns.Campaigns``,
        ``ad_api.api.st.creatives.Creatives``,
        ``ad_api.api.st.creatives_moderations.CreativesModerations``,
        ``ad_api.api.st.creatives_preview.CreativesPreview``,
        ``ad_api.api.st.forecasts.Forecasts``,
        ``ad_api.api.st.locations.Locations``,
        ``ad_api.api.st.targets.Targets``

Sponsored TV operations organized by functional area.

.. _st-ad-groups:

AdGroups
--------

.. autoclass:: ad_api.api.st.ad_groups.AdGroups
   :noindex:
   :no-members:

.. _st-create-ad-groups:

create_ad_groups
~~~~~~~~~~~~~~~~

POST /st/adGroups -- CreateSponsoredTvAdGroups

.. automethod:: ad_api.api.st.ad_groups.AdGroups.create_ad_groups
   :noindex:

.. _st-update-ad-groups:

update_ad_groups
~~~~~~~~~~~~~~~~

PUT /st/adGroups -- UpdateSponsoredTvAdGroups

.. automethod:: ad_api.api.st.ad_groups.AdGroups.update_ad_groups
   :noindex:

.. _st-delete-ad-groups:

delete_ad_groups
~~~~~~~~~~~~~~~~

POST /st/adGroups/delete -- DeleteSponsoredTvAdGroups

.. automethod:: ad_api.api.st.ad_groups.AdGroups.delete_ad_groups
   :noindex:

.. _st-list-ad-groups:

list_ad_groups
~~~~~~~~~~~~~~

POST /st/adGroups/list -- ListSponsoredTvAdGroups

.. automethod:: ad_api.api.st.ad_groups.AdGroups.list_ad_groups
   :noindex:

.. _st-ads:

Ads
---

.. autoclass:: ad_api.api.st.ads.Ads
   :noindex:
   :no-members:

.. _st-create-ads:

create_ads
~~~~~~~~~~

POST /st/ads -- CreateSponsoredTvAds

.. automethod:: ad_api.api.st.ads.Ads.create_ads
   :noindex:

.. _st-update-ads:

update_ads
~~~~~~~~~~

PUT /st/ads -- UpdateSponsoredTvAds

.. automethod:: ad_api.api.st.ads.Ads.update_ads
   :noindex:

.. _st-delete-ads:

delete_ads
~~~~~~~~~~

POST /st/ads/delete -- DeleteSponsoredTvAds

.. automethod:: ad_api.api.st.ads.Ads.delete_ads
   :noindex:

.. _st-list-ads:

list_ads
~~~~~~~~

POST /st/ads/list -- ListSponsoredTvAds

.. automethod:: ad_api.api.st.ads.Ads.list_ads
   :noindex:

.. _st-campaigns:

Campaigns
---------

.. autoclass:: ad_api.api.st.campaigns.Campaigns
   :noindex:
   :no-members:

.. _st-create-campaigns:

create_campaigns
~~~~~~~~~~~~~~~~

POST /st/campaigns -- CreateSponsoredTvCampaigns

.. automethod:: ad_api.api.st.campaigns.Campaigns.create_campaigns
   :noindex:

.. _st-update-campaigns:

update_campaigns
~~~~~~~~~~~~~~~~

PUT /st/campaigns -- UpdateSponsoredTvCampaigns

.. automethod:: ad_api.api.st.campaigns.Campaigns.update_campaigns
   :noindex:

.. _st-delete-campaigns:

delete_campaigns
~~~~~~~~~~~~~~~~

POST /st/campaigns/delete -- DeleteSponsoredTvCampaigns

.. automethod:: ad_api.api.st.campaigns.Campaigns.delete_campaigns
   :noindex:

.. _st-list-campaigns:

list_campaigns
~~~~~~~~~~~~~~

POST /st/campaigns/list -- ListSponsoredTvCampaigns

.. automethod:: ad_api.api.st.campaigns.Campaigns.list_campaigns
   :noindex:

.. _st-creatives:

Creatives
---------

.. autoclass:: ad_api.api.st.creatives.Creatives
   :noindex:
   :no-members:

.. _st-create-creatives:

create_creatives
~~~~~~~~~~~~~~~~

POST /st/creatives -- CreateSponsoredTvCreatives

.. automethod:: ad_api.api.st.creatives.Creatives.create_creatives
   :noindex:

.. _st-update-creatives:

update_creatives
~~~~~~~~~~~~~~~~

PUT /st/creatives -- UpdateSponsoredTvCreatives

.. automethod:: ad_api.api.st.creatives.Creatives.update_creatives
   :noindex:

.. _st-list-creatives:

list_creatives
~~~~~~~~~~~~~~

POST /st/creatives/list -- ListSponsoredTvCreatives

.. automethod:: ad_api.api.st.creatives.Creatives.list_creatives
   :noindex:

.. _st-creatives-moderations:

CreativesModerations
--------------------

.. autoclass:: ad_api.api.st.creatives_moderations.CreativesModerations
   :noindex:
   :no-members:

.. _st-list-creatives-moderations:

list_creatives_moderations
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /st/creatives/moderations/list -- ListSponsoredTvCreativesModerations

.. automethod:: ad_api.api.st.creatives_moderations.CreativesModerations.list_creatives_moderations
   :noindex:

.. _st-list-creatives-moderations-policy-violations:

list_creatives_moderations_policy_violations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /st/creatives/moderations/policyViolations/list -- ListSponsoredTvCreativesModerationsPolicyViolations

.. automethod:: ad_api.api.st.creatives_moderations.CreativesModerations.list_creatives_moderations_policy_violations
   :noindex:

.. _st-creatives-preview:

CreativesPreview
----------------

.. autoclass:: ad_api.api.st.creatives_preview.CreativesPreview
   :noindex:
   :no-members:

.. _st-preview-creative:

preview_creative
~~~~~~~~~~~~~~~~

POST /st/creatives/preview -- PreviewSponsoredTvCreative

.. automethod:: ad_api.api.st.creatives_preview.CreativesPreview.preview_creative
   :noindex:

.. _st-forecasts:

Forecasts
---------

.. autoclass:: ad_api.api.st.forecasts.Forecasts
   :noindex:
   :no-members:

.. _st-forecast:

forecast
~~~~~~~~

POST /st/forecasts -- SponsoredTvForecasts

.. automethod:: ad_api.api.st.forecasts.Forecasts.forecast
   :noindex:

.. _st-locations:

Locations
---------

.. autoclass:: ad_api.api.st.locations.Locations
   :noindex:
   :no-members:

.. _st-create-locations:

create_locations
~~~~~~~~~~~~~~~~

POST /st/locations -- CreateSponsoredTvLocations

.. automethod:: ad_api.api.st.locations.Locations.create_locations
   :noindex:

.. _st-delete-locations:

delete_locations
~~~~~~~~~~~~~~~~

POST /st/locations/delete -- DeleteSponsoredTvLocations

.. automethod:: ad_api.api.st.locations.Locations.delete_locations
   :noindex:

.. _st-list-locations:

list_locations
~~~~~~~~~~~~~~

POST /st/locations/list -- ListSponsoredTvLocations

.. automethod:: ad_api.api.st.locations.Locations.list_locations
   :noindex:

.. _st-targets:

TargetingClauses
----------------

.. autoclass:: ad_api.api.st.targets.Targets
   :noindex:
   :no-members:

.. _st-create-targets:

create_targets
~~~~~~~~~~~~~~

POST /st/targets -- CreateSponsoredTvTargetingClauses

.. automethod:: ad_api.api.st.targets.Targets.create_targets
   :noindex:

.. _st-update-targets:

update_targets
~~~~~~~~~~~~~~

PUT /st/targets -- UpdateSponsoredTvTargetingClauses

.. automethod:: ad_api.api.st.targets.Targets.update_targets
   :noindex:

.. _st-delete-targets:

delete_targets
~~~~~~~~~~~~~~

POST /st/targets/delete -- DeleteSponsoredTvTargetingClauses

.. automethod:: ad_api.api.st.targets.Targets.delete_targets
   :noindex:

.. _st-list-targets:

list_targets
~~~~~~~~~~~~

POST /st/targets/list -- ListSponsoredTvTargetingClauses

.. automethod:: ad_api.api.st.targets.Targets.list_targets
   :noindex:
