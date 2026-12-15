"""Deals /dsp/inventory/deals and /dsp/inventorySourceDeals.

Contract: Deals 3.0, part of *Deal management*. Eight read routes, plain
``vnd.deals.v1`` except the last one, which speaks ``vnd.dspinventorysourcedeals``.

**All 200: nothing here writes.** Note that ``/dsp/inventorySourceDeals/list``
has no ``inventory/`` in the middle, unlike its siblings.

``ClientId`` is the only required header; ``Scope`` and ``AccountId`` are
optional. The last route requires all three.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDeals(Client):
    r"""Deals - /dsp/inventory/deals

    Documentation: https://advertising.amazon.com/API/docs/en-us/deals-performance-and-exchanges
    """

    @sp_endpoint('/dsp/inventory/deals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists deals. Read only.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the deals.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/performance/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_performance(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists deal performance. Read only.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the performance.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/exchanges/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_exchanges(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the exchanges a deal can run on. Read only.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the exchanges.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/inferredAttributes/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inferred_attributes(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inferred attributes across deals. Read only.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the attributes.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/inferredAttributes', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_deal_inferred_attributes(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the inferred attributes of one deal. Read only.

        Path Parameters

        dealId
            (str): the deal. [required]

        Query Params

        includeMediaTypes, includeDevices, includeLocations, includeEnvironments
            [optional]

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the attributes.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/inferredAttributes/supplySellers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_supply_sellers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inferred supply sellers for a deal. Read only.

        Path Parameters

        dealId
            (str): The deal ID (path parameter, required)

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        body
            (dict, required): Request payload. Fields:

            filter
                (dict): DealListInferredSupplySellersFilterRequest

                supplySellerIds
                    (list[str]): Supply seller IDs to filter by, max 1000
            sort
                (dict): DealListInferredSupplySellersSort

                sortBy
                    (str): Sort field (SUPPLY_SELLER_ID, SUPPLY_SELLER_NAME)
                sortOrder
                    (str): ASC or DESC
            paging
                (dict): PagingRequestV2

                maxResults
                    (int): Page size, 1-1000
                nextToken
                    (str): Pagination token
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the sellers.
            Request media type: ``application/vnd.deals.v{version}+json``
            Response media type: ``application/vnd.deals.v{version}+json``
            Response fields: supplySellers[] with supplySellerId, supplySellerName,
            nextToken, totalResults
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/lineItems', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_line_items(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the line items of a deal. Read only.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the line items.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventorySourceDeals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_source_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the deals of the inventory sources. Read only.

        This one does not sit under ``/dsp/inventory``, and its media type is
        ``dspinventorysourcedeals``, not ``deals``.

        Keyword Args

        version
            (str): the version in the media type, ``1``. [optional]
        selector
            (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the deals.
        """
        media_type = 'application/vnd.dspinventorysourcedeals.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
