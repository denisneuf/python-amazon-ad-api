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

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the exchanges.
            Response schema: ``InventorySourceExchangesListResponse``.
            | **exchanges** (list): Array of exchange objects.
            |   Each: **exchangeId** (str), **name** (str), **country** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
