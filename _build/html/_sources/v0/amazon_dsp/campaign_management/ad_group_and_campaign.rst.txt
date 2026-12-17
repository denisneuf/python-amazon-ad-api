Ad Group and Campaign
=====================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-and-campaign
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdGroupandCampaign-V1_prod_3p.json

The campaigns and ad groups of a DSP advertiser: create them, update them, and
list them.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    ad_group_and_campaign/create_campaigns
    ad_group_and_campaign/update_campaigns
    ad_group_and_campaign/list_campaigns
    ad_group_and_campaign/create_ad_groups
    ad_group_and_campaign/update_ad_groups
    ad_group_and_campaign/list_ad_groups

.. autoclass:: ad_api.api.dsp.DspAdGroupAndCampaign
    :noindex:

    ### Endpoint map

    Six operations over four paths: the PATCH and the POST share
    ``/dsp/v1/campaigns``, and so do the two over ``/dsp/v1/adGroups``, which is
    why the vendor tree counts this entry once per path.

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/campaigns``
         - ``create_campaigns``
         - ``207``
       * - ``PATCH /dsp/v1/campaigns``
         - ``update_campaigns``
         - ``207``
       * - ``POST /dsp/v1/campaigns/list``
         - ``list_campaigns``
         - ``200``
       * - ``POST /dsp/v1/adGroups``
         - ``create_ad_groups``
         - ``207``
       * - ``PATCH /dsp/v1/adGroups``
         - ``update_ad_groups``
         - ``207``
       * - ``POST /dsp/v1/adGroups/list``
         - ``list_ad_groups``
         - ``200``

    ### 207 on every write

    The four writes answer **207**, one result per entity: a campaign that fails
    does not hide the ones that were created. The two ``list`` routes answer 200,
    because a read either succeeds or does not.

    ### No version here

    Everything is ``application/json``: no ``vnd`` type, no version argument. Do
    not add a ``version`` to these methods.

    ### The headers

    ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are
    **required**; ``Amazon-Advertising-API-Scope`` is optional and ``selector``
    picks between it and the account id.

    ### Example

    .. code-block:: python

        from ad_api.api import DspAdGroupAndCampaign

        client = DspAdGroupAndCampaign(account='my_account', debug=False)

        client.create_campaigns(body=[{...}], selector='account_id')
        rows = client.list_campaigns(body={...}, selector='account_id')
