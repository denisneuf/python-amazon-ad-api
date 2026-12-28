Frequency groups associations
=============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group-association
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupAssociationV1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupAssociationV1_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.frequency_associations.DspFrequencyAssociations``

Frequency groups associations operations.

.. autoclass:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations
   :noindex:
   :no-members:

.. _dsp-freq-assoc-update-advertiser:

associate_advertisers
---------------------

PUT /frequencyGroups/v1/advertiserAssociations -- updateFrequencyGroupAdvertiserAssociationsV1

Updates the list of frequency group and advertiser associations for a given entity. Accepts a maximum of 100 entries. Each entry represents the final association state for that advertiser. If the frequency group is an empty string ("advertiserId": "id", "frequencyGroupId": ""), the advertiser will be disassociated; otherwise ("advertiserId": "id", "frequencyGroupId": "id") the advertiser and frequency group will be associated.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.associate_advertisers
   :noindex:

.. _dsp-freq-assoc-list-advertiser:

list_advertiser_associations
----------------------------

POST /frequencyGroups/v1/advertiserAssociations/list -- listFrequencyGroupAdvertiserAssociationsV1

Lists all associations between specified frequency groups or advertisers. Either a list of frequencyGroupIds or a list of advertiserIds should be provided, not both.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.list_advertiser_associations
   :noindex:

.. _dsp-freq-assoc-list-advertisers:

list_advertisers
----------------

POST /frequencyGroups/v1/advertisers/list -- listAdvertisersFrequencyGroupAssociationsV1

Provides a list of available advertisers and their frequency group association under an entity.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.list_advertisers
   :noindex:

.. _dsp-freq-assoc-update-campaign:

associate_campaigns
-------------------

PUT /frequencyGroups/v1/campaignAssociations -- updateFrequencyGroupCampaignAssociationsV1

Updates the list of frequency group and campaign associations for a given advertiser. Accepts a maximum of 2000 entries. Each entry represents the final association state for that campaign. If the frequency group is an empty string ("campaignId": "id", "frequencyGroupId": ""), the campaign will be disassociated; otherwise ("campaignId": "id", "frequencyGroupId": "id") the campaign and frequency group will be associated.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.associate_campaigns
   :noindex:

.. _dsp-freq-assoc-list-campaign:

list_campaign_associations
--------------------------

POST /frequencyGroups/v1/campaignAssociations/list -- listFrequencyGroupCampaignAssociationsV1

Lists all associations between specified frequency groups or campaigns. Either a list of frequencyGroupIds or a list of campaignIds must be provided, not both.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.list_campaign_associations
   :noindex:

.. _dsp-freq-assoc-list-campaigns:

list_campaigns
--------------

POST /frequencyGroups/v1/campaigns/list -- listCampaignsFrequencyGroupAssociationsV1

Provides a list of available campaigns/orders and their frequency group association under an advertiser.

.. automethod:: ad_api.api.dsp.frequency_associations.DspFrequencyAssociations.list_campaigns
   :noindex:
