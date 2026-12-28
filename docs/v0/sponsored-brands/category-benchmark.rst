Category benchmark
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/category-benchmark
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredBrandsCategoryBenchmark_prod_3p.json
    * - **Class**
      - ``ad_api.api.sb.Benchmarks``

Sponsored Brands Category Benchmark provides category-level performance benchmarks.

.. autoclass:: ad_api.api.sb.Benchmarks
   :noindex:
   :no-members:

.. _category-benchmark-list_brands:

list_brands
-----------

GET /benchmarks/brands -- getBrands

.. automethod:: ad_api.api.sb.Benchmarks.list_brands
   :noindex:

.. _category-benchmark-list_brand_and_category:

list_brand_and_category
-----------------------

POST /benchmarks/brands/{brandName}/categories/{categoryId} -- getTimeSeries

.. automethod:: ad_api.api.sb.Benchmarks.list_brand_and_category
   :noindex:

.. _category-benchmark-list_brands_and_categories:

list_brands_and_categories
--------------------------

POST /benchmarks/brandsAndCategories -- getReportData

.. automethod:: ad_api.api.sb.Benchmarks.list_brands_and_categories
   :noindex: