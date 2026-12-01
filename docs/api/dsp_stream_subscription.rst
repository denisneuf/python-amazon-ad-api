DSP Stream Subscription
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json

Subscriptions to the DSP stream. Four routes on
``/dsp/streams/subscriptions`` that declare ``Amazon-Ads-Account-ID``, the
header the client does not carry, so the call stops at
``MissingEndpointHeader`` before reaching the network.

Sending it by hand answers 401 on the test account: the account has no DSP
Stream permission. The code follows the contract.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    stream/create_dsp_subscription
    stream/update_dsp_subscription
    stream/get_dsp_subscription
    stream/list_dsp_subscriptions

.. automethod:: ad_api.api.Stream.create_dsp_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.update_dsp_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.get_dsp_subscription
    :no-index:

.. automethod:: ad_api.api.Stream.list_dsp_subscriptions
    :no-index:

