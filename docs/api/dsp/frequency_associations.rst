Frequency groups associations
=============================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group-association
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupAssociationV1_prod_3p.json

Which frequency groups apply to which advertisers and campaigns.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_frequency_associations/associate_advertisers
    dsp_frequency_associations/list_advertiser_associations
    dsp_frequency_associations/list_advertisers
    dsp_frequency_associations/associate_campaigns
    dsp_frequency_associations/list_campaign_associations
    dsp_frequency_associations/list_campaigns


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - PUT
      - ``/frequencyGroups/v1/advertiserAssociations``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.associate_advertisers`
    * - POST
      - ``/frequencyGroups/v1/advertiserAssociations/list``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.list_advertiser_associations`
    * - POST
      - ``/frequencyGroups/v1/advertisers/list``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.list_advertisers`
    * - PUT
      - ``/frequencyGroups/v1/campaignAssociations``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.associate_campaigns`
    * - POST
      - ``/frequencyGroups/v1/campaignAssociations/list``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.list_campaign_associations`
    * - POST
      - ``/frequencyGroups/v1/campaigns/list``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyAssociations.list_campaigns`

.. autoclass:: ad_api.api.dsp.DspFrequencyAssociations
    :noindex:

    ### Endpoint map

    Six routes in three pairs: associate, list the associations, and list the
    candidates.

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``PUT /frequencyGroups/v1/advertiserAssociations``
         - ``associate_advertisers``
         - ``201``
       * - ``POST /frequencyGroups/v1/advertiserAssociations/list``
         - ``list_advertiser_associations``
         - ``207``
       * - ``POST /frequencyGroups/v1/advertisers/list``
         - ``list_advertisers``
         - ``200``
       * - ``PUT /frequencyGroups/v1/campaignAssociations``
         - ``associate_campaigns``
         - ``204``
       * - ``POST /frequencyGroups/v1/campaignAssociations/list``
         - ``list_campaign_associations``
         - ``207``
       * - ``POST /frequencyGroups/v1/campaigns/list``
         - ``list_campaigns``
         - ``200``

    ### Four success codes, two empty answers

    ``201`` when the advertiser association is created, ``204`` when the campaign
    one is updated, ``207`` on the two association lists because each entry
    answers on its own, and ``200`` on the two candidate lists.

    Both ``PUT`` routes answer with **no body**. Code that prints the payload will
    print nothing: check the status, not the content.

    ### The headers

    All three are **required** here, unlike its sibling Frequency groups:
    ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope`` and
    ``Amazon-Ads-AccountId``. ``selector`` picks between the last two.

    ### Example

    .. code-block:: python

        from ad_api.api import DspFrequencyAssociations

        client = DspFrequencyAssociations(account='my_account', debug=False)

        client.associate_campaigns(body={...}, selector='account_id')
        rows = client.list_campaign_associations(body={}, selector='account_id')