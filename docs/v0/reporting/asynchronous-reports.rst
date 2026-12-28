Reporting (version 3)
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/offline-report-prod-3p
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/OfflineReport_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/OfflineReport_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.reports.Reports``

Offline (Asynchronous) Reports API creates, retrieves, and deletes report generation jobs for Amazon Advertising products (Sponsored Products, Sponsored Brands, Sponsored Display, Sponsored TV, DSP). Reports are generated asynchronously and downloaded via a presigned URL when complete.

.. autoclass:: ad_api.api.reports.Reports
   :noindex:
   :no-members:

.. _asynchronous-reports-post-report:

post_report
-----------

POST /reporting/reports -- createAsyncReport

.. automethod:: ad_api.api.reports.Reports.post_report
   :noindex:

.. _asynchronous-reports-delete-report:

delete_report
-------------

DELETE /reporting/reports/{reportId} -- deleteAsyncReport

.. automethod:: ad_api.api.reports.Reports.delete_report
   :noindex:

.. _asynchronous-reports-get-report:

get_report
----------

GET /reporting/reports/{reportId} -- getAsyncReport

.. automethod:: ad_api.api.reports.Reports.get_report
   :noindex:

.. _asynchronous-reports-download-report:

download_report
---------------

Helper method to download a completed report from the presigned URL returned by get_report. Not part of the official Amazon Advertising API.

.. automethod:: ad_api.api.reports.Reports.download_report
   :noindex:
