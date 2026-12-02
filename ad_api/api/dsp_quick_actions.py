"""Quick actions /dsp/v1/quickactions.

Contract: DSP Quick Actions 3.0, the *Quick actions* entry at the end of the DSP
tree. Five operations: create executions in bulk, read them in bulk, execute one
action, read one execution, and start an execution.

**Three required headers here, and two of them are unique in this package:**

- ``Amazon-Advertising-API-AdvertiserId``
- ``Amazon-Advertising-API-MarketplaceId``

Neither appears in any other DSP family, so they are **not** in the identity
header set ``sp_endpoint`` knows: they travel as plain headers that the method
sets itself, taken from the call. ``ClientId`` is required too;
``Amazon-Ads-AccountId`` is optional.

**The media types pair up by request, and the version is ``1.0``:**

- ``vnd.dspbatchcreateexecutionsrequest.v1.0`` -> ``...response.v1``
- ``vnd.dspbatchgetexecutionsrequest.v1.0`` -> ``...response.v1``
- ``vnd.dspexecution.v1`` on the three single-execution routes

Note the asymmetry: the **request** carries ``v1.0`` and the **answer** carries
``v1``. Both come from the same ``version`` argument, and the ``.0`` is dropped
on the answer side.

Success codes: **207** on the two batch routes, **201** on the execute, ``200``
on the read and the start.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspQuickActions(Client):
    r"""Quick actions - /dsp/v1/quickactions

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-quick-actions
    """

    def _identity_headers(self, kwargs):
        """The advertiser and marketplace headers, which no other DSP route takes."""
        advertiser = kwargs.pop("advertiserId", None)
        marketplace = kwargs.pop("marketplaceId", None)
        if not advertiser or not marketplace:
            raise ValueError(
                "advertiserId and marketplaceId are required: the contract makes "
                "Amazon-Advertising-API-AdvertiserId and "
                "Amazon-Advertising-API-MarketplaceId mandatory on every route "
                "of this family.")
        return {"Amazon-Advertising-API-AdvertiserId": advertiser,
                "Amazon-Advertising-API-MarketplaceId": marketplace}

    @sp_endpoint('/dsp/v1/quickactions/batchCreateExecutions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def batch_create_executions(self, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Creates executions in bulk.

        Keyword Args

        - ``advertiserId`` (str): goes in ``Amazon-Advertising-API-AdvertiserId``. [required]
        - ``marketplaceId`` (str): goes in ``Amazon-Advertising-API-MarketplaceId``. [required]
        - ``version`` (str): version in the media type, ``1.0``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per execution.
        """
        media_type = 'application/vnd.dspbatchcreateexecutionsrequest.v' + version + '+json'
        accept = 'application/vnd.dspbatchcreateexecutionsresponse.v' + version.split('.')[0] + '+json'
        headers = {"Accept": accept, "Content-Type": media_type}
        headers.update(self._identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/batchGetExecutions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def batch_get_executions(self, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Reads executions in bulk.

        Keyword Args

        - ``advertiserId`` (str): goes in ``Amazon-Advertising-API-AdvertiserId``. [required]
        - ``marketplaceId`` (str): goes in ``Amazon-Advertising-API-MarketplaceId``. [required]
        - ``version`` (str): version in the media type, ``1.0``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspbatchgetexecutionsrequest.v' + version + '+json'
        accept = 'application/vnd.dspbatchgetexecutionsresponse.v' + version.split('.')[0] + '+json'
        headers = {"Accept": accept, "Content-Type": media_type}
        headers.update(self._identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def create_execution(self, actionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Executes one quick action.

        Path Parameters

        - ``actionId`` (str): the action. [required]

        Keyword Args

        - ``advertiserId`` (str): the advertiser header. [required]
        - ``marketplaceId`` (str): the marketplace header. [required]
        - ``preview`` (str): ``preview`` query, run it without applying. [optional]
        - ``version`` (str): version in the media type, ``1.0``. [optional]

        Returns
            ApiResponse, **201 created**, with the execution.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        headers.update(self._identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions/{}', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_execution(self, actionId, executionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Reads one execution.

        Path Parameters

        - ``actionId`` (str): the action. [required]
        - ``executionId`` (str): the execution. [required]

        Keyword Args

        - ``advertiserId`` (str): the advertiser header. [required]
        - ``marketplaceId`` (str): the marketplace header. [required]
        - ``version`` (str): version in the media type, ``1.0``. [optional]

        Returns
            ApiResponse, ``200``, with the execution.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type}
        headers.update(self._identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId, executionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions/{}/start', method='PUT',
                 headers=['Amazon-Ads-AccountId'])
    def start_execution(self, actionId, executionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Starts an execution that was created in preview mode.

        Path Parameters

        - ``actionId`` (str): the action. [required]
        - ``executionId`` (str): the execution. [required]

        Keyword Args

        - ``advertiserId`` (str): the advertiser header. [required]
        - ``marketplaceId`` (str): the marketplace header. [required]
        - ``omitStepIds``: steps to skip. [optional]
        - ``version`` (str): version in the media type, ``1.0``. [optional]

        Returns
            ApiResponse, ``200``, with the execution.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type}
        headers.update(self._identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId, executionId),
                             params=kwargs, headers=headers)
