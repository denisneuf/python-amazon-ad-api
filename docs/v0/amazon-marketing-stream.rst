Amazon Marketing Stream
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonMarketingStream_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.stream.Stream``

Amazon Marketing Stream operations.

.. autoclass:: ad_api.api.stream.Stream
   :noindex:
   :no-members:

.. _amazon-marketing-stream-dsp-stream-subscription:

DSP Stream Subscription
-----------------------

.. _amazon-marketing-stream-create-dsp-subscription:

create_dsp_subscription
~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/streams/subscriptions -- createDspStreamSubscription (media type: amazonmarketingstreamsubscriptions.v1)

.. automethod:: ad_api.api.stream.Stream.create_dsp_subscription
   :noindex:

.. _amazon-marketing-stream-list-dsp-subscriptions:

list_dsp_subscriptions
~~~~~~~~~~~~~~~~~~~~~~

GET /dsp/streams/subscriptions -- listDspStreamSubscriptions

.. automethod:: ad_api.api.stream.Stream.list_dsp_subscriptions
   :noindex:

.. _amazon-marketing-stream-get-dsp-subscription:

get_dsp_subscription
~~~~~~~~~~~~~~~~~~~~

GET /dsp/streams/subscriptions/{subscriptionId} -- getDspStreamSubscription

.. automethod:: ad_api.api.stream.Stream.get_dsp_subscription
   :noindex:

.. _amazon-marketing-stream-update-dsp-subscription:

update_dsp_subscription
~~~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/streams/subscriptions/{subscriptionId} -- updateDspStreamSubscription

.. automethod:: ad_api.api.stream.Stream.update_dsp_subscription
   :noindex:

.. _amazon-marketing-stream-stream-subscription:

Stream Subscription
-------------------

.. _amazon-marketing-stream-create-subscription:

create_subscription
~~~~~~~~~~~~~~~~~~~

POST /streams/subscriptions -- createSubscription (media type: amazonmarketingstreamsubscriptions.v1)

.. automethod:: ad_api.api.stream.Stream.create_subscription
   :noindex:

.. _amazon-marketing-stream-list-subscriptions:

list_subscriptions
~~~~~~~~~~~~~~~~~~

GET /streams/subscriptions -- listSubscriptions

.. automethod:: ad_api.api.stream.Stream.list_subscriptions
   :noindex:

.. _amazon-marketing-stream-get-subscription:

get_subscription
~~~~~~~~~~~~~~~~

GET /streams/subscriptions/{subscriptionId} -- getSubscription

.. automethod:: ad_api.api.stream.Stream.get_subscription
   :noindex:

.. _amazon-marketing-stream-update-subscription:

update_subscription
~~~~~~~~~~~~~~~~~~~

PUT /streams/subscriptions/{subscriptionId} -- updateSubscription

.. automethod:: ad_api.api.stream.Stream.update_subscription
   :noindex: