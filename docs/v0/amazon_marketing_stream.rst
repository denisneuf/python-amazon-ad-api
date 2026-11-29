Amazon Marketing Stream
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json

Subscriptions to the Amazon Marketing Stream data feed. The vendor splits them in
two groups: subscriptions to the DSP stream and subscriptions to the stream of
the sponsored ads products. Only the second group is implemented.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - DSP Stream Subscription
      - no
    * - :doc:`Stream Subscription <../api/stream>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Stream Subscription <../api/stream>
