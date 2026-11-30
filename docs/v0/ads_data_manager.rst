Ads Data Manager
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/ads-data-manager
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdsDataManager_prod_3p.json


Ads data manager (ADM) lets advertisers and their partners onboard
first-party data once and reuse it across the ad products.

.. note::

    The contract identifies the caller with ``Amazon-Ads-AccountId`` or
    ``Amazon-Ads-Manager-Account-ID`` and never mentions
    ``Amazon-Advertising-API-Scope``. The client only knows
    ``Amazon-Ads-AccountId``, so that is what these methods declare.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    ads_data_manager/audiences
    ads_data_manager/terms

.. autoclass:: ad_api.api.AdsDataManager
    :noindex:

    ### Example, the read side

    .. code-block:: python

        from ad_api.api import AdsDataManager

        adm = AdsDataManager(account='default')
        datasets = adm.list_audience_datasets(selector='account_id')
        terms = adm.get_terms(selector='account_id')
        if not terms.payload['hasAccepted']:
            print('terms pending, token', terms.payload['agreementToken'])

    Only the read side is here so far: the other ADM sections (data rooms,
    datasets, identity deletion, sharing rules) are not documented yet.
