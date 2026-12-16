"""Discovery - Apps /dsp/v1/apps/list.

Contract: Discovery - Apps - V1 3.0. One read route, plain ``application/json``.

``ClientId`` is the only required header here; ``Scope`` and
``Amazon-Ads-AccountId`` are both optional in the contract.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryApps(Client):
    r"""Discovery - Apps - /dsp/v1/apps

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-apps
    """

    @sp_endpoint('/dsp/v1/apps/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_apps(self, **kwargs) -> ApiResponse:
        r"""
        Lists the apps a campaign can target. Read only.

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]
            | **searchTerm** (str): Search term for app name. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the apps.
            Response schema: ``AppsListResponse``.
            | **apps** (list): Array of app objects.
            |   Each: **appId** (str), **name** (str), **platform** (str), **storeUrl** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
