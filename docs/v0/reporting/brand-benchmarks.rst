Brand Benchmarks
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/brand-benchmarks
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BrandBenchmarks_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BrandBenchmarks_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.brand_benchmarks.BrandBenchmarks``

Brand Benchmarks surfaces the advertiser and brand benchmark reports (ABVP) published for a brand: a metadata listing of every report available for an advertiser, and a download link for one report at one index date.

.. autoclass:: ad_api.api.brand_benchmarks.BrandBenchmarks
   :noindex:
   :no-members:

.. _brand-benchmarks-list-advertiser-report-metadata:

list_advertiser_report_metadata
-------------------------------

GET /insights/brandBenchmarks/advertisers/{advertiserId}/allReportMetadata -- ListAdvertiserReportMetadata

.. automethod:: ad_api.api.brand_benchmarks.BrandBenchmarks.list_advertiser_report_metadata
   :noindex:

.. _brand-benchmarks-get-advertiser-report:

get_advertiser_report
---------------------

GET /insights/brandBenchmarks/advertisers/{advertiserId}/reports/{reportType}/indexDates/{indexDate} -- GetAdvertiserReport

.. automethod:: ad_api.api.brand_benchmarks.BrandBenchmarks.get_advertiser_report
   :noindex:
