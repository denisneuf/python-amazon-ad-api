.. rst-class:: hide-me

Version 2
=========

.. rubric:: Sponsored Products campaign management (version 2)
   :class: fake-h1


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/2-0/openapi
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-products/2-0/openapi.yaml

.. warning::

   **DEPRECATED** - This version is deprecated. Use Version 3 instead.
   The endpoints in this version were deprecated on March 27, 2024.

Sponsored Products v2 API (legacy). All operations use ``Amazon-Advertising-API-Scope`` for profile identification and ``Amazon-Advertising-API-ClientId`` for client identification.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Bid Recommendations <bid-recommendations-v2>`
     - ``get_ad_group_bid_recommendations``,
       ``get_keyword_bid_recommendations``,
       ``create_keyword_bid_recommendations``,
       ``get_bid_recommendations``.
     - not implemented
   * - :doc:`Snapshots <snapshots-v2>`
     - ``request_snapshot``, ``get_snapshot_status``,
       ``download_snapshot``.
     - not implemented
   * - :doc:`Suggested Keywords <suggested-keywords-v2>`
     - ``get_ad_group_suggested_keywords``,
       ``get_ad_group_suggested_keywords_ex``,
       ``get_asin_suggested_keywords``,
       ``bulk_get_asin_suggested_keywords``.
     - not implemented

.. toctree::
   :hidden:
   :maxdepth: 2

   Bid Recommendations <bid-recommendations-v2>
   Snapshots <snapshots-v2>
   Suggested Keywords <suggested-keywords-v2>
