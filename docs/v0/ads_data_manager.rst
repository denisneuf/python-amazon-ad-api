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

    The contract does not use the same identity header on every route, and it
    never names the three the client knows:

    * ``Amazon-Ads-Manager-Account-ID`` (with the ``ID`` in capitals) is
      declared on all 17 routes. It is **not** the header the client sends:
      credentials carry ``Amazon-Advertising-API-Manager-Account``, which is a
      different name, and no route of this family declares it.
    * ``Amazon-Ads-AccountId`` is declared on 13 of them: every Datasets route,
      the audiences ingest route, Data rooms get and metadata, Identity
      Deletion, Sharing Rules and both Terms routes.
    * The three routes that list, create or read an Audience DataSet
      (``GET /adm/audiences``, ``POST /adm/audiences`` and
      ``GET /adm/audiences/{dataSetId}``) do **not** declare
      ``Amazon-Ads-AccountId``: on those the only identity header in the
      contract is the manager one above.
    * ``Amazon-Advertising-API-Scope`` is not declared on any route.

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
