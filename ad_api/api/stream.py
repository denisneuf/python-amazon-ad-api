"""Amazon Marketing Stream /streams and /dsp/streams.

Contract: Amazon Marketing Stream 3.0. Two branches, the advertiser one under
``/streams/subscriptions`` and the DSP one under ``/dsp/streams/subscriptions``,
with the same four operations each.

The two branches do not declare the same identity header. The advertiser routes
take ``Amazon-Ads-AccountId`` and ``Amazon-Advertising-API-Scope``, both
optional; the DSP routes take ``Amazon-Ads-Account-ID``, with the ``ID`` in
capitals and required. They are different names, so each branch declares its own.

Both branches send and accept
``application/vnd.amazonmarketingstreamsubscriptions.v<n>+json``. The media type
is built in the method body from the ``version`` argument, as the Sponsored TV
module does with ``stCampaign.v<n>``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Stream(Client):
    r"""Amazon Marketing Stream - /streams and /dsp/streams

    Documentation: https://advertising.amazon.com/API/docs/en-us/amazon-marketing-stream/openapi
    """

    # ------------------------------------------------------------------
    # Stream Subscription
    # ------------------------------------------------------------------

    @sp_endpoint('/streams/subscriptions', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_subscription(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Requests a new subscription.

        Request Body [Required]
            | **dataSetId** (str): the data set to subscribe to.
            | **clientRequestToken** (str): caller token to make retries
            |   idempotent.
            | **destinationArn** (str): AWS ARN of the destination (SQS, Firehose).
            | **destination** (object): ``{"sqsDestination": {"queueArn": ...}}``
            |   or ``{"firehoseDestination": {...}}``.
            | **notes** (str). [optional]

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``selector`` (str): ``'account_id'`` or ``'profile_id'``. [optional]

        Returns
            ApiResponse with ``subscriptionId`` and ``clientRequestToken``.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/streams/subscriptions/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_subscription(self, subscription_id: str, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Updates an existing subscription.

        Path Parameters

        - ``subscription_id`` (str): the subscription. [required]

        Request Body [Optional]
            | **status** (str): the only accepted value is ``ARCHIVED``.
            | **notes** (str).

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``selector`` (str): ``'account_id'`` or ``'profile_id'``. [optional]

        Returns
            ApiResponse
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(fill_query_params(kwargs.pop('path'), subscription_id),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/streams/subscriptions/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_subscription(self, subscription_id: str, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Fetches one subscription.

        Path Parameters

        - ``subscription_id`` (str): the subscription. [required]

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``selector`` (str): ``'account_id'`` or ``'profile_id'``. [optional]

        Returns
            ApiResponse with the StreamSubscription: ``subscriptionId``,
            ``dataSetId``, ``destination``, ``status``, ``createdDate``, ``notes``.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(fill_query_params(kwargs.pop('path'), subscription_id),
                             params=kwargs, headers=headers)

    @sp_endpoint('/streams/subscriptions', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_subscriptions(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Lists the subscriptions.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``maxResults`` (int): 1 to 5000. [optional]
        - ``startingToken`` (str): pagination token. [optional]
        - ``selector`` (str): ``'account_id'`` or ``'profile_id'``. [optional]

        Returns
            ApiResponse with ``subscriptions`` and ``nextToken``.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # DSP Stream Subscription
    # ------------------------------------------------------------------

    @sp_endpoint('/dsp/streams/subscriptions', method='POST',
                 headers=['Amazon-Ads-Account-ID'])
    def create_dsp_subscription(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Requests a new DSP subscription.

        Request Body [Required]
            | **dataSetId** (str): the data set to subscribe to.
            | **clientRequestToken** (str): caller token to make retries
            |   idempotent.
            | **destinationArn** (str): AWS ARN of the destination.
            | **destination** (object): SQS or Firehose destination.
            | **notes** (str). [optional]

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with ``subscriptionId`` and ``clientRequestToken``.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/streams/subscriptions/{}', method='PUT',
                 headers=['Amazon-Ads-Account-ID'])
    def update_dsp_subscription(self, subscription_id: str, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Updates an existing DSP subscription.

        Path Parameters

        - ``subscription_id`` (str): the subscription. [required]

        Request Body [Optional]
            | **status** (str): ``ARCHIVED``.
            | **notes** (str).

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(fill_query_params(kwargs.pop('path'), subscription_id),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/streams/subscriptions/{}', method='GET',
                 headers=['Amazon-Ads-Account-ID'])
    def get_dsp_subscription(self, subscription_id: str, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Fetches one DSP subscription.

        Path Parameters

        - ``subscription_id`` (str): the subscription. [required]

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the StreamSubscription.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(fill_query_params(kwargs.pop('path'), subscription_id),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/streams/subscriptions', method='GET',
                 headers=['Amazon-Ads-Account-ID'])
    def list_dsp_subscriptions(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Lists the DSP subscriptions.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``maxResults`` (int): page size. [optional]
        - ``startingToken`` (str): pagination token. [optional]

        Returns
            ApiResponse with ``subscriptions`` and ``nextToken``.
        """
        schema = 'application/vnd.amazonmarketingstreamsubscriptions.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)
