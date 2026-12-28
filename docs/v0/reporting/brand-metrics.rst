Brand metrics
==============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/brand-metrics-openapi
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BrandMetrics_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BrandMetrics_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.brand_metrics.BrandMetrics``

Brand Metrics provides a measurement solution that quantifies opportunities for your brand at each stage of the customer journey on Amazon. It quantifies the number of customers in the awareness and consideration marketing funnel stages and measures shopping engagements with your brand on Amazon.

.. autoclass:: ad_api.api.brand_metrics.BrandMetrics
   :noindex:
   :no-members:

.. _brand-metrics-post-report:

post_report
-----------

POST /insights/brandMetrics/report -- generateBrandMetricsReport

.. automethod:: ad_api.api.brand_metrics.BrandMetrics.post_report
   :noindex:

.. _brand-metrics-get-report:

get_report
----------

GET /insights/brandMetrics/report/{reportId} -- getBrandMetricsReport

.. automethod:: ad_api.api.brand_metrics.BrandMetrics.get_report
   :noindex:

.. _brand-metrics-download-report:

download_report
---------------

Helper method to download a completed report from the presigned URL returned by get_report. Not part of the official Amazon Advertising API.

.. automethod:: ad_api.api.brand_metrics.BrandMetrics.download_report
   :noindex:
