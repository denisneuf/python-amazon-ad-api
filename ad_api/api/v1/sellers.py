from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class Sellers(Client):
    r"""
    Sellers(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Sellers endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.

    The contract declares AccountId and the Manager variant
    Amazon-Ads-Manager-AccountId, both optional; marked with
    the canonical Manager header the client sends.
    """

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/query/sellers', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_sellers(self, **kwargs) -> ApiResponse:
        r"""
        query_sellers(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Sellers (operationId: QuerySeller)

        Query sellers. A seller is a business entity that has the rights to sell a publisher's advertising inventory and holds accounts with suppliers that send that inventory to Amazon DSP. Use this API to search sellers by ID or name, for example to identify a seller when creating a deal or commitment.

        Request Body [Required]
            | **adProductFilter** (SellerAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **nameFilter** (SellerNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (SellerNameFilterType) : [required] Enum [ BROAD_MATCH ]
            | **nextToken** (string) : [optional]
            | **sellerIdFilter** (SellerSellerIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **sellerParentIdFilter** (SellerSellerParentIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **sort** (list<SellerSortOption>) : [optional] 0..1 items
                | **by** (SellerSortOptionsFields) : [required] Specify which field to order by. name: ASCENDING,DESCENDING. Enum [ name ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **sellers** (list<Seller>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **isActive** (bool) : [optional] Whether this seller is currently active.
                | **isConfidential** (bool) : [optional] Whether identity is confidential per IAB sellers.json.
                | **name** (string) : [optional] Display name. Normalized across all advertising systems. NULL when isConfidential is true.
                | **sellerId** (string) : [required] The unique identifier of the seller (Long serialized as String).
                | **sellerParentId** (string) : [optional] The identifier of the parent holding company that owns this seller.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
