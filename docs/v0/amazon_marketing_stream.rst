Amazon Marketing Stream
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json

Subscriptions to the Amazon Marketing Stream data feed. The contract has eight
routes in two branches: subscriptions to the sponsored ads stream under
``/streams/subscriptions``, and subscriptions to the DSP stream under
``/dsp/streams/subscriptions``. Both are implemented, four methods each.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - :doc:`DSP Stream Subscription <../api/stream>`
      - yes
    * - :doc:`Stream Subscription <../api/stream>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Stream Subscription <../api/stream>

.. note::

    The two branches do not take the same identity header, and the contract is
    only half right about it.

    On ``/streams/subscriptions`` the contract names
    ``Amazon-Ads-AccountId`` and ``Amazon-Advertising-API-Scope``, both optional.
    Measured against the service, only the scope works: sending
    ``Amazon-Ads-Account-ID`` with the advertiser account id, or with the manager
    account id, answers 400 "profile ID required", and the scope answers 200. The
    four advertiser routes therefore declare
    ``headers=['Amazon-Advertising-API-Scope']``.

    On ``/dsp/streams/subscriptions`` the contract names one header,
    ``Amazon-Ads-Account-ID``, with the ``ID`` in capitals. That name is not in
    the client's ``_IDENTITY_HEADERS``, which carries
    ``Amazon-Advertising-API-Manager-Account`` instead, so the client cannot send
    it and the call stops at ``MissingEndpointHeader`` before reaching the
    network. The four DSP routes declare it anyway, so the contract is honoured
    and the reason is in the error.

    What is not proven: the DSP branch has never answered 200. Sending the header
    by hand, with either identifier from the credentials, answers 401 "customer is
    not authorized to access account". The account has no DSP Stream permission;
    the code follows the contract.

    Both branches send and accept
    ``application/vnd.amazonmarketingstreamsubscriptions.v<n>+json``. The media
    type is built from the ``version`` argument, which defaults to 1.
