Reporting
=========

Version 3 reporting, brand metrics, brand benchmarks, store insights
and marketing mix modeling. For a complete runnable script, see
:doc:`/reporting-example`.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Version 3 reporting <reporting/asynchronous-reports>`
     - Offline (Asynchronous) Reports API creates, retrieves, and deletes
       report generation jobs for Amazon Advertising products (Sponsored
       Products, Sponsored Brands, Sponsored Display, Sponsored TV, DSP).
     - ``ad_api.api.reports.Reports``
   * - :doc:`Brand Metrics (beta) <reporting/brand-metrics>`
     - Brand Metrics provides a measurement solution that quantifies
       opportunities for your brand at each stage of the customer journey
       on Amazon.
     - ``ad_api.api.brand_metrics.BrandMetrics``
   * - :doc:`Brand Benchmarks <reporting/brand-benchmarks>`
     - Brand Benchmarks surfaces the advertiser and brand benchmark
       reports (ABVP) published for a brand: a metadata listing of every
       report available for an advertiser, and a download link for one
       report at one index date.
     - ``ad_api.api.brand_benchmarks.BrandBenchmarks``
   * - :doc:`Store insights <reporting/store-insights>`
     - Read engagement and insight metrics for a Brand Store.
     - ``ad_api.api.stores.Stores``
   * - :doc:`Marketing Mix Modeling <reporting/marketing-mix-modeling>`
     - Marketing Mix Modeling provides aggregated Amazon sales and media
       performance signals for building MMM datasets: brand groups,
       campaigns and products behind each group, per-group overrides, and
       asynchronous reports returning signed urls.
     - ``ad_api.api.marketing_mix_modeling.MarketingMixModeling``

.. toctree::
   :hidden:
   :maxdepth: 2

   Version 3 reporting <reporting/asynchronous-reports>
   Brand Metrics (beta) <reporting/brand-metrics>
   reporting/brand-benchmarks
   reporting/store-insights
   reporting/marketing-mix-modeling
