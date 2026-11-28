Sponsored Products
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod

Campaigns, ad groups, product ads, keywords, negative keywords, targeting and
reports. Two generations are published under this entry: version 3, the current
one and the only one with a module in this library, and version 2, deprecated and
no longer callable.

.. list-table::
    :header-rows: 1
    :widths: 34 14 52

    * - Page
      - In this library
      - Notes
    * - :doc:`Version 3 <../sp>`
      - yes
      - 22 resources across campaigns, ad groups, keywords, targeting, budget
        rules and recommendations.
    * - :doc:`Version 2 <../sp_v2>`
      - no
      - Deprecated. Three groups kept as pages so the tree matches the vendor
        sidebar; the routes no longer answer.

.. toctree::
    :maxdepth: 1
    :hidden:

    Version 3 <../sp>
    Version 2 <../sp_v2>
