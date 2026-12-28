Targets API
===========

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-targets
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLTargetsContract_prod_3p.json>`_
   * - **Specification (Sponsored Products)**
     - `AmazonAdsAPISPTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPTargetsContract_prod_3p.json>`_
   * - **Specification (SP Global)**
     - `AmazonAdsAPISPGLOBALTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPGLOBALTargetsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBTargetsContract_prod_3p.json>`_
   * - **Specification (Amazon DSP)**
     - `AmazonAdsAPIDSPTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIDSPTargetsContract_prod_3p.json>`_
   * - **Specification (Sponsored Television)**
     - `AmazonAdsAPISTTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISTTargetsContract_prod_3p.json>`_
   * - **Specification (Sponsored Display)**
     - `AmazonAdsAPISDTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISDTargetsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.targets.Targets``

Target operations across ad products; the product is selected in the
request body via ``adProductFilter`` on query and ``adProduct`` on
create.

Headers: marked Scope + AccountId, as the All Ad Products contract
declares both as optional with ``Amazon-Ads-ClientId`` required, so
``selector=`` decides when the credentials carry both identifiers:
``selector='profile_id'`` for one marketplace, ``selector='account_id'``
for all marketplaces. Tested on 2026-12-28 with an account carrying
profile, account and manager identifiers: the query answered 200 with
the Scope selector and 400 "Multi marketplace query requests only
support query by primary resource id" with the AccountId selector.

The Amazon DSP contract has no update operation: it declares only
create, delete and query.

.. autoclass:: ad_api.api.v1.targets.Targets
   :noindex:
   :no-members:

.. _v1-targets-create-targets:

create_targets
--------------

POST /adsApi/v1/create/targets -- CreateTarget

.. automethod:: ad_api.api.v1.targets.Targets.create_targets
   :noindex:

.. _v1-targets-delete-targets:

delete_targets
--------------

POST /adsApi/v1/delete/targets -- DeleteTarget

.. automethod:: ad_api.api.v1.targets.Targets.delete_targets
   :noindex:

.. _v1-targets-query-targets:

query_targets
-------------

POST /adsApi/v1/query/targets -- QueryTarget

.. automethod:: ad_api.api.v1.targets.Targets.query_targets
   :noindex:

.. _v1-targets-update-targets:

update_targets
--------------

POST /adsApi/v1/update/targets -- UpdateTarget

.. automethod:: ad_api.api.v1.targets.Targets.update_targets
   :noindex:
