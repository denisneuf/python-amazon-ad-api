Stream Subscription
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json

Subscriptions to the sponsored ads stream. Four routes on
``/streams/subscriptions`` that declare
``Amazon-Advertising-API-Scope``: the contract names the advertiser account
header too, but the service answers 400 "profile ID required" with it.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    stream/create_subscription
    stream/update_subscription
    stream/get_subscription
    stream/list_subscriptions

.. automethod:: ad_api.api.Stream.create_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.update_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.get_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.list_subscriptions
    :no-index:

