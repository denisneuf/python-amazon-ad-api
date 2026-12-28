Ads API
=======

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-ads
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdsContract_prod_3p.json>`_
   * - **Specification (Sponsored Products)**
     - `AmazonAdsAPISPAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPAdsContract_prod_3p.json>`_
   * - **Specification (SP Global)**
     - `AmazonAdsAPISPGLOBALAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPGLOBALAdsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBAdsContract_prod_3p.json>`_
   * - **Specification (Amazon DSP)**
     - `AmazonAdsAPIDSPAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIDSPAdsContract_prod_3p.json>`_
   * - **Specification (Sponsored Television)**
     - `AmazonAdsAPISTAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISTAdsContract_prod_3p.json>`_
   * - **Specification (Sponsored Display)**
     - `AmazonAdsAPISDAdsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISDAdsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.ads.Ads``

Ad operations.

The All Ad Products, Sponsored Products, Sponsored Brands and
Sponsored Display contracts declare ``Amazon-Ads-AccountId`` as
optional, ``Amazon-Ads-ClientId`` as required and
``Amazon-Advertising-API-Scope`` as optional; the SP Global and
Amazon DSP contracts require ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` and declare no Scope; the Sponsored
Television contract requires ``Amazon-Ads-ClientId`` and
``Amazon-Advertising-API-Scope`` and declares no AccountId. The
methods carry no ``headers=`` marking: pass ``account_id`` as a
method argument and it is sent as ``Amazon-Ads-AccountId``.

The Amazon DSP contract has no delete operation: it declares only
create, query and update.

.. autoclass:: ad_api.api.v1.ads.Ads
   :noindex:
   :no-members:

.. _v1-ads-create-ads:

create_ads
----------

POST /adsApi/v1/create/ads -- CreateAd

.. automethod:: ad_api.api.v1.ads.Ads.create_ads
   :noindex:

.. _v1-ads-delete-ads:

delete_ads
----------

POST /adsApi/v1/delete/ads -- DeleteAd

.. automethod:: ad_api.api.v1.ads.Ads.delete_ads
   :noindex:

.. _v1-ads-query-ads:

query_ads
---------

POST /adsApi/v1/query/ads -- QueryAd

.. automethod:: ad_api.api.v1.ads.Ads.query_ads
   :noindex:

.. _v1-ads-update-ads:

update_ads
----------

POST /adsApi/v1/update/ads -- UpdateAd

.. automethod:: ad_api.api.v1.ads.Ads.update_ads
   :noindex:
