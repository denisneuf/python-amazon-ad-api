Reports
=======

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi#tag/Reports
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/3-0/openapi.yaml
    * - **Class**
      - ``ad_api.api.sb.Reports``

.. autoclass:: ad_api.api.sb.Reports
   :noindex:
   :no-members:

.. _v3-post-report:

post_report
-----------

POST /v2/hsa/{recordType}/report -- Requests the creation of a report containing performance data related to Sponsored Brands campaigns.

.. automethod:: ad_api.api.sb.Reports.post_report
   :noindex:

.. _v3-get-report:

get_report
----------

GET /v2/reports/{reportId} -- Returns the status of a previously requested report.

.. automethod:: ad_api.api.sb.Reports.get_report
   :noindex:

.. _v3-download-report:

download_report
---------------

Helper method to download a previously requested report. Not part of the official Amazon Advertising API; the 3.0 contract declares GET /v2/reports/{reportId}/download -- downloadReport, which this helper does not wrap as an official operation.

.. automethod:: ad_api.api.sb.Reports.download_report
   :noindex: