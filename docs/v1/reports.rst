Reports API
===========

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-reports
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLReportsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLReportsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.reports.Reports``

Reports: create, delete and retrieve.

Headers: no identity header (``headers=[]``). The contract declares only
``Amazon-Ads-ClientId`` as required, so no Scope, AccountId or Manager-
Account travels, even if the credentials carry them. Tested on
2026-12-28: retrieve answered 400 on the body (``reportIds`` required),
not on the header.

.. autoclass:: ad_api.api.v1.reports.Reports
   :noindex:
   :no-members:

.. _v1-reports-create-report:

create_report
-------------

POST /adsApi/v1/create/reports -- AdsApiv1CreateReport

.. automethod:: ad_api.api.v1.reports.Reports.create_report
   :noindex:

.. _v1-reports-delete-report:

delete_report
-------------

POST /adsApi/v1/delete/reports -- AdsApiv1DeleteReport

.. automethod:: ad_api.api.v1.reports.Reports.delete_report
   :noindex:

.. _v1-reports-retrieve-report:

retrieve_report
---------------

POST /adsApi/v1/retrieve/reports -- AdsApiv1RetrieveReport

.. automethod:: ad_api.api.v1.reports.Reports.retrieve_report
   :noindex:
