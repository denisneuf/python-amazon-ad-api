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

    The contract declares two identity headers, and it lists both on all 17
    routes:

    * ``Amazon-Ads-Manager-Account-ID``, with the ``ID`` in capitals. It is not
      a name the client sends: credentials carry
      ``Amazon-Advertising-API-Manager-Account``, which is a different string.
      Measured against the service, it accepts the value of
      ``manager_account_id`` under this name too, and rejects an invented
      value, so the header is read rather than ignored.
    * ``Amazon-Ads-AccountId``. On some routes it identifies a DSP Rodeo entity
      or advertiser account, on others a global ad account, and each needs its
      own permission set.

    Where the two appear differs from route to route. Some declare both in the
    OpenAPI ``parameters`` array; the audiences routes that list, create or
    read a DataSet declare only the manager one there and name
    ``Amazon-Ads-AccountId`` in the operation description instead. Read
    together, both headers are present on every route of the family.

    What the module supports today is ``Amazon-Ads-AccountId``: it is what the
    client sends and what the 17 routes accept. ``Amazon-Ads-Manager-Account-ID``
    stays unimplemented until there is a way to supply it, which matters for a
    caller that has a manager id and no advertiser account.

    ``Amazon-Advertising-API-Scope``, the legacy profile header, is declared on
    none of these routes and is not what this family reads.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    ads_data_manager/audiences
    ads_data_manager/datarooms
    ads_data_manager/datasets
    ads_data_manager/identity_deletion
    ads_data_manager/sharing_rules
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
