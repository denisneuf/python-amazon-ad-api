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

    Eight read-only endpoints. Most use ``application/vnd.deals.v{version}+json``;
    ``list_inventory_source_deals`` uses ``application/vnd.dspinventorysourcedeals.v{version}+json``.
    ``ClientId`` required; ``Scope`` and ``AccountId`` optional (last route requires all three).
    All endpoints return ``200``.
    """

    @sp_endpoint('/dsp/inventory/deals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists deals. Read only.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.deals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria. Contains optional sub-fields:
                   dealIdFilter (with dealIds list[str]),
                   inventorySourceIdFilter (with inventorySourceIds list[str]).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **deals**
                 - list
                 - Array of deal objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Deal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **dealId**
                 - str
                 - Deal identifier.
               * - **name**
                 - str
                 - Deal name.
               * - **dealType**
                 - str
                 - Deal type.
               * - **exchange**
                 - str
                 - Exchange name.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/performance/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_performance(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists deal performance. Read only.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.deals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria. Contains optional sub-fields:
                   dealIdFilter (with dealIds list[str]).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **performance**
                 - list
                 - Array of deal performance objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Deal Performance** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **dealId**
                 - str
                 - Deal identifier.
               * - **impressions**
                 - int
                 - Impression count.
               * - **clicks**
                 - int
                 - Click count.
               * - **spend**
                 - object
                 - Spend details (amount, currency).

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/exchanges/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_exchanges(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the exchanges a deal can run on. Read only.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.deals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **pagination**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **exchanges**
                 - list
                 - Array of exchange objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Exchange** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **exchangeId**
                 - str
                 - Exchange identifier.
               * - **name**
                 - str
                 - Exchange name.
               * - **type**
                 - str
                 - Exchange type.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/inferredAttributes/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inferred_attributes(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inferred attributes across deals. Read only.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.deals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria. Contains optional sub-fields:
                   dealIdFilter (with dealIds list[str]).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **attributes**
                 - list
                 - Array of inferred attribute objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Inferred Attribute** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **dealId**
                 - str
                 - Deal identifier.
               * - **mediaTypes**
                 - list[str]
                 - Media types.
               * - **devices**
                 - list[str]
                 - Device types.
               * - **locations**
                 - list[str]
                 - Geographic locations.
               * - **environments**
                 - list[str]
                 - Environments.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/inferredAttributes', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_deal_inferred_attributes(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the inferred attributes of one deal. Read only.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters
            - **includeMediaTypes** (bool): Include media types. [optional]
            - **includeDevices** (bool): Include devices. [optional]
            - **includeLocations** (bool): Include locations. [optional]
            - **includeEnvironments** (bool): Include environments. [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **mediaTypes**
                 - list[str]
                 - Media types.
               * - **devices**
                 - list[str]
                 - Device types.
               * - **locations**
                 - list[str]
                 - Geographic locations.
               * - **environments**
                 - list[str]
                 - Environments.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type
        }
        path = fill_query_params(kwargs.pop('path'), dealId)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/inferredAttributes/supplySellers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_supply_sellers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inferred supply sellers for a deal. Read only.

        **dealId** (str): The deal ID (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.deals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filter**
                 - object
                 - **Yes**
                 - Filter criteria. Contains optional sub-fields:
                   supplySellerIds (list[str], max 1000).
               * - **sort**
                 - object
                 - No
                 - Sort configuration. Contains optional sub-fields:
                   sortBy (str: SUPPLY_SELLER_ID, SUPPLY_SELLER_NAME),
                   sortOrder (str: ASC, DESC).
               * - **paging**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   maxResults (int: 1-1000), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **supplySellers**
                 - list
                 - Array of supply seller objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Supply Seller** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **supplySellerId**
                 - str
                 - Supply seller identifier.
               * - **supplySellerName**
                 - str
                 - Supply seller name.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), dealId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/lineItems', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_deal_line_items(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the line items of a deal. Read only.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.deals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **lineItems**
                 - list
                 - Array of line item objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Line Item** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **lineItemId**
                 - str
                 - Line item identifier.
               * - **name**
                 - str
                 - Line item name.
               * - **state**
                 - str
                 - Line item state.
               * - **budget**
                 - object
                 - Budget details.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.deals.v' + version + '+json'
        headers = {
            'Accept': media_type
        }
        path = fill_query_params(kwargs.pop('path'), dealId)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventorySourceDeals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_source_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the deals of the inventory sources. Read only.

        This one does not sit under ``/dsp/inventory``, and its media type is
        ``dspinventorysourcedeals``, not ``deals``.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspinventorysourcedeals.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria. Contains optional sub-fields:
                   inventorySourceIdFilter (with inventorySourceIds list[str]).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100), nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspinventorysourcedeals.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **deals**
                 - list
                 - Array of deal objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Deal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **dealId**
                 - str
                 - Deal identifier.
               * - **name**
                 - str
                 - Deal name.
               * - **inventorySourceId**
                 - str
                 - Inventory source identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspinventorysourcedeals.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
