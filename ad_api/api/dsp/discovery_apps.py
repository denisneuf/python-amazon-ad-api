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

        Operation ID: ``listAppsV1``

        Request Body (application/json, optional)
            Filter object for pagination and search.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]
            - **searchTerm** (str): Search term for app name. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with AppsListResponse.

            - **apps** (list): Array of app objects.

              Each app object:

              - **appId** (str): App identifier.
              - **name** (str): App name.
              - **platform** (str): Platform (e.g., iOS, Android).
              - **storeUrl** (str): App store URL.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
