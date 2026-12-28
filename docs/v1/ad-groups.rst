AdGroups API
============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-adgroups
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdGroupsContract_prod_3p.json>`_
   * - **Specification (Sponsored Products)**
     - `AmazonAdsAPISPAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPAdGroupsContract_prod_3p.json>`_
   * - **Specification (SP Global)**
     - `AmazonAdsAPISPGLOBALAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPGLOBALAdGroupsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBAdGroupsContract_prod_3p.json>`_
   * - **Specification (Amazon DSP)**
     - `AmazonAdsAPIDSPAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIDSPAdGroupsContract_prod_3p.json>`_
   * - **Specification (Sponsored Television)**
     - `AmazonAdsAPISTAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISTAdGroupsContract_prod_3p.json>`_
   * - **Specification (Sponsored Display)**
     - `AmazonAdsAPISDAdGroupsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISDAdGroupsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.ad_groups.AdGroups``

Ad group operations.

The All Ad Products, Sponsored Products, Sponsored Brands, Sponsored
Television and Sponsored Display contracts declare
``Amazon-Ads-AccountId`` as optional, ``Amazon-Ads-ClientId`` as
required and ``Amazon-Advertising-API-Scope`` as optional; the
SP Global and Amazon DSP contracts require ``Amazon-Ads-AccountId``
and ``Amazon-Ads-ClientId`` and declare no Scope. The methods carry
no ``headers=`` marking: pass ``account_id`` as a method argument and
it is sent as ``Amazon-Ads-AccountId``.

The Amazon DSP and Sponsored Television contracts have no delete
operation: they declare only create, query and update.

.. autoclass:: ad_api.api.v1.ad_groups.AdGroups
   :noindex:
   :no-members:

.. _v1-ad-groups-create-ad-groups:

create_ad_groups
----------------

POST /adsApi/v1/create/adGroups -- CreateAdGroup

.. automethod:: ad_api.api.v1.ad_groups.AdGroups.create_ad_groups
   :noindex:

.. _v1-ad-groups-delete-ad-groups:

delete_ad_groups
----------------

POST /adsApi/v1/delete/adGroups -- DeleteAdGroup

.. automethod:: ad_api.api.v1.ad_groups.AdGroups.delete_ad_groups
   :noindex:

.. _v1-ad-groups-query-ad-groups:

query_ad_groups
---------------

POST /adsApi/v1/query/adGroups -- QueryAdGroup

.. automethod:: ad_api.api.v1.ad_groups.AdGroups.query_ad_groups
   :noindex:

.. _v1-ad-groups-update-ad-groups:

update_ad_groups
----------------

POST /adsApi/v1/update/adGroups -- UpdateAdGroup

.. automethod:: ad_api.api.v1.ad_groups.AdGroups.update_ad_groups
   :noindex:
