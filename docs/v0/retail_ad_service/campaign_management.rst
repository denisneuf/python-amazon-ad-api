Campaign management
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/retail-ad-service
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdvertiserAPIforRetailAdService_prod_3p.json


The API that enables advertisers to run campaigns through Amazon Ads on
retailers launched on Amazon Retail Ad Service.

.. warning::

    Every route of this family has answered ``403`` with
    ``Invalid key=value pair (missing equal-sign) in Authorization header``.
    That text comes from a gateway that expects an AWS SigV4 signature, not
    from the service, and it does not change with the identity header, with
    or without a body. No ``200`` has been seen on this family. The modules
    follow the contract; the gate is outside it.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    campaign_management/campaigns
    campaign_management/ad_groups
    campaign_management/product_ads
    campaign_management/targets

.. autoclass:: ad_api.api.RasCampaignManagement
    :noindex:

    ### Example, the read side

    .. code-block:: python

        from ad_api.api import RasCampaignManagement

        ras = RasCampaignManagement(account='default')
        campaigns = ras.list_campaigns(body={'maxResults': 100})
        for campaign in campaigns.payload['campaigns']:
            print(campaign['campaignId'], campaign['name'], campaign['state'])

    The create, update and delete methods answer ``207 MultiStatus``: read
    ``success`` and ``error`` in the payload, one entry per entity with its
    index, before reporting that anything was written.
