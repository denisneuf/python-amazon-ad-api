"""Discovery - Apps /dsp/v1/apps/list.

Contract: Discovery - Apps - V1 3.0. One read route, plain ``application/json``.

``Amazon-Advertising-API-ClientId`` is the only required header; ``Scope`` and
``Amazon-Ads-AccountId`` are both optional in the contract.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryApps(Client):
    r"""Discovery - Apps - /dsp/v1/apps

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-apps

    Discovers targetable mobile apps for DSP campaigns. Single POST route with
    plain ``application/json``. Only ``ClientId`` required; ``Scope`` and
    ``AccountId`` optional. ``selector`` chooses ``profile_id`` | ``account_id``.
    Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/apps/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_apps(self, **kwargs) -> ApiResponse:
        r"""
        Lists the apps a campaign can target. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.
               * - **searchTerm**
                 - str
                 - No
                 - Search term for app name.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Advertiser account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with AppsListResponse.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **apps**
             - list
             - Array of app objects.
           * - **apps[].appId**
             - str
             - App identifier.
           * - **apps[].name**
             - str
             - App name.
           * - **apps[].platform**
             - str
             - Platform (e.g., iOS, Android).
           * - **apps[].storeUrl**
             - str
             - App store URL.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)