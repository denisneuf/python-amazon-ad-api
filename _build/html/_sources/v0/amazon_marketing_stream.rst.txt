Amazon Marketing Stream
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json

.. list-table::
    :header-rows: 1
    :widths: 34 22 44

    * - Section of the vendor tree
      - In this library
      - Page
    * - DSP Stream Subscription
      - yes
      - :doc:`DSP Stream Subscription <../api/dsp/stream_subscription>`
    * - Stream Subscription
      - yes
      - :doc:`Stream Subscription <../api/stream_subscription>`

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    DSP Stream Subscription <../api/dsp/stream_subscription>
    Stream Subscription <../api/stream_subscription>
    Amazon Marketing Stream <../api/stream>

**Stream Subscription**, ``/streams/subscriptions``
    The tag names one identity header: ``Amazon-Ads-AccountId``. Measured
    against the service, that header does not identify the caller here: sending
    it with the advertiser account id answers 400 "profile ID required", which is
    the service saying it found no profile. Sending
    ``Amazon-Advertising-API-Scope`` with the profile instead answers 200. The
    four routes therefore declare
    ``headers=['Amazon-Advertising-API-Scope']``.

**DSP Stream Subscription**, ``/dsp/streams/subscriptions``
    The tag names one identity header, ``Amazon-Ads-Account-ID``, with the
    ``ID`` in capitals. That name is not in the client's
    ``_IDENTITY_HEADERS``, which carries
    ``Amazon-Advertising-API-Manager-Account`` instead, so the client cannot send
    it and the call stops at ``MissingEndpointHeader`` before reaching the
    network. The four routes declare it anyway, so the contract is honoured and
    the reason is in the error.

    What is not proven: this branch has never answered 200. Sending the header by
    hand, with the advertiser account id as its value, answers 401 "customer is
    not authorized to access account". The account has no DSP Stream permission;
    the code follows the contract.

Both branches send and accept
``application/vnd.amazonmarketingstreamsubscriptions.v<n>+json``. The media type is
built from the ``version`` argument, which defaults to 1.
