AdExtensions API
================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-adextensions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdExtensionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdExtensionsContract_prod_3p.json>`_
   * - **Specification (Sponsored Products)**
     - `AmazonAdsAPISPAdExtensionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPAdExtensionsContract_prod_3p.json>`_
   * - **Specification (SP Global)**
     - `AmazonAdsAPISPGLOBALAdExtensionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPGLOBALAdExtensionsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBAdExtensionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBAdExtensionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.ad_extensions.AdExtensions``

Ad extension operations. There is no delete operation.

The All Ad Products, Sponsored Products and Sponsored Brands contracts
declare ``Amazon-Ads-AccountId`` as optional, ``Amazon-Ads-ClientId``
as required and ``Amazon-Advertising-API-Scope`` as optional; the
SP Global contract requires ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` and declares no Scope. The methods carry no
``headers=`` marking: pass ``account_id`` as a method argument and it
is sent as ``Amazon-Ads-AccountId``.

.. autoclass:: ad_api.api.v1.ad_extensions.AdExtensions
   :noindex:
   :no-members:

.. _v1-ad-extensions-create-ad-extensions:

create_ad_extensions
--------------------

POST /adsApi/v1/create/adExtensions -- CreateAdExtension

.. automethod:: ad_api.api.v1.ad_extensions.AdExtensions.create_ad_extensions
   :noindex:

.. _v1-ad-extensions-query-ad-extensions:

query_ad_extensions
-------------------

POST /adsApi/v1/query/adExtensions -- QueryAdExtension

.. automethod:: ad_api.api.v1.ad_extensions.AdExtensions.query_ad_extensions
   :noindex:

.. _v1-ad-extensions-update-ad-extensions:

update_ad_extensions
--------------------

POST /adsApi/v1/update/adExtensions -- UpdateAdExtension

.. automethod:: ad_api.api.v1.ad_extensions.AdExtensions.update_ad_extensions
   :noindex:
