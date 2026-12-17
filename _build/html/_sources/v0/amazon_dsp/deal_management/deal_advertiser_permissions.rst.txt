Deal advertiser permissions
===========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/deal-advertiser-permissions
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealAdvertiserPermissions_prod_3p.json

Which advertisers can run on a deal, and which Amazon recommends for it.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    deal_advertiser_permissions/get_permissions
    deal_advertiser_permissions/create_permissions
    deal_advertiser_permissions/delete_permissions
    deal_advertiser_permissions/list_deal_advertisers
    deal_advertiser_permissions/update_deal_advertisers
    deal_advertiser_permissions/list_recommended_advertisers
    deal_advertiser_permissions/update_recommended_advertisers
    deal_advertiser_permissions/delete_recommended_advertisers

.. autoclass:: ad_api.api.dsp.DspDealAdvertiserPermissions
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``GET /dsp/inventory/deals/{dealId}/advertiserPermissions``
         - ``get_permissions``
         - ``200``
       * - ``POST /dsp/inventory/deals/{dealId}/advertiserPermissions``
         - ``create_permissions``
         - ``201 (no body)``
       * - ``DELETE /dsp/inventory/deals/{dealId}/advertiserPermissions``
         - ``delete_permissions``
         - ``200 (no body)``
       * - ``GET /dsp/inventory/deals/{dealId}/advertiserPermissions/advertiserList``
         - ``list_deal_advertisers``
         - ``200``
       * - ``PUT /dsp/inventory/deals/{dealId}/advertiserPermissions/advertiserList``
         - ``update_deal_advertisers``
         - ``207``
       * - ``POST /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertiser/list``
         - ``list_recommended_advertisers``
         - ``200``
       * - ``PUT /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertisers``
         - ``update_recommended_advertisers``
         - ``207``
       * - ``DELETE /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertisers``
         - ``delete_recommended_advertisers``
         - ``200 (no body)``

    ### Notes

    **Four success codes:** ``201`` on the create, ``207`` on the two bulk writes, ``200`` on the reads, ``200`` **with no body** on the two DELETEs.

    Only ``ClientId`` and ``Scope``: **no account id header**.

    The media types carry capital letters: ``dspDealAdvertiserPermissionsResource``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDealAdvertiserPermissions

        client = DspDealAdvertiserPermissions(account='my_account', debug=False)

        res = client.get_permissions(...)
