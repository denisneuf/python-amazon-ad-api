StreamSubscriptions API
=======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-streamsubscriptions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLStreamSubscriptionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLStreamSubscriptionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.stream_subscriptions.StreamSubscriptions``

Stream subscriptions: create, delete, query and retrieve.

Headers: the contract declares only ``Amazon-Ads-ClientId``
as required, with no identity header, but the routes are
marked Scope + AccountId; ``selector=`` picks which
identifier travels. No group test is recorded yet.

.. autoclass:: ad_api.api.v1.stream_subscriptions.StreamSubscriptions
   :noindex:
   :no-members:

.. _v1-stream-subscriptions-create-stream-subscriptions:

create_stream_subscriptions
---------------------------

POST /adsApi/v1/create/streamSubscriptions -- AdsApiv1CreateStreamSubscription

.. automethod:: ad_api.api.v1.stream_subscriptions.StreamSubscriptions.create_stream_subscriptions
   :noindex:

.. _v1-stream-subscriptions-delete-stream-subscriptions:

delete_stream_subscriptions
---------------------------

POST /adsApi/v1/delete/streamSubscriptions -- AdsApiv1DeleteStreamSubscription

.. automethod:: ad_api.api.v1.stream_subscriptions.StreamSubscriptions.delete_stream_subscriptions
   :noindex:

.. _v1-stream-subscriptions-query-stream-subscriptions:

query_stream_subscriptions
--------------------------

POST /adsApi/v1/query/streamSubscriptions -- AdsApiv1QueryStreamSubscription

.. automethod:: ad_api.api.v1.stream_subscriptions.StreamSubscriptions.query_stream_subscriptions
   :noindex:

.. _v1-stream-subscriptions-retrieve-stream-subscriptions:

retrieve_stream_subscriptions
-----------------------------

POST /adsApi/v1/retrieve/streamSubscriptions -- AdsApiv1RetrieveStreamSubscription

.. automethod:: ad_api.api.v1.stream_subscriptions.StreamSubscriptions.retrieve_stream_subscriptions
   :noindex:
