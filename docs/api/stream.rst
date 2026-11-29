Stream Subscription
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi#tag/Stream-Subscription

Subscriptions to the Amazon Marketing Stream data feed: create a subscription,
update it, read one and list them. All four live on
``/streams/subscriptions`` in ``ad_api/api/stream.py``, class ``Stream``.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    stream/create_subscription
    stream/update_subscription
    stream/get_subscription
    stream/list_subscriptions

.. autoclass:: ad_api.api.Stream
    :noindex:
