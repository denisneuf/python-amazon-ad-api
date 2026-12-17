"""Discovery - Inventory Source Exchanges /dsp/v1/inventorySourceExchanges/list.

Contract: Discovery - Inventory Source Exchanges - V1 3.0. One read route, plain
``application/json``.

``ClientId`` is required; ``Scope`` and ``Amazon-Ads-AccountId`` are optional.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryInventorySourceExchanges(Client):
    r"""Discovery - Inventory Source Exchanges - /dsp/v1/inventorySourceExchanges

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-inventory-source-exchanges
    """

    @sp_endpoint('/dsp/v1/inventorySourceExchanges/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_source_exchanges(self, **kwargs) -> ApiResponse:
        r"""
        Lists the inventory source exchanges. Read only.

        Operation ID: ``listInventorySourceExchangesV1``

        Request Body (application/json, optional)
            Filter object for pagination.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with InventorySourceExchangesListResponse.

            - **exchanges** (list): Array of exchange objects.

              Each exchange object:

              - **exchangeId** (str): Exchange identifier.
              - **name** (str): Exchange name.
              - **country** (str): Country code.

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
