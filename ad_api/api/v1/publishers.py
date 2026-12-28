from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class Publishers(Client):
    r"""
    Publishers(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Publishers endpoints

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
    @sp_endpoint('/adsApi/v1/query/publishers', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_publishers(self, **kwargs) -> ApiResponse:
        r"""
        query_publishers(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Publishers (operationId: QueryPublisher)

        Query publishers. A publisher is a business entity that operates the apps, sites, or video streams where ads are displayed. Use this API to search publishers by ID or name, for example to understand and compare where your ads run.

        Request Body [Required]
            | **adProductFilter** (PublisherAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **nameFilter** (PublisherNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (PublisherNameFilterType) : [required] Enum [ BROAD_MATCH ]
            | **nextToken** (string) : [optional]
            | **publisherIdFilter** (PublisherPublisherIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **publisherOwnerIdFilter** (PublisherPublisherOwnerIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **rootDomainFilter** (PublisherRootDomainFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (PublisherRootDomainFilterType) : [required] Enum [ BROAD_MATCH ]
            | **sort** (list<PublisherSortOption>) : [optional] 0..1 items
                | **by** (PublisherSortOptionsFields) : [required] Specify which field to order by. name: ASCENDING,DESCENDING. Enum [ name ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **publishers** (list<Publisher>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **isActive** (bool) : [optional] Whether this publisher is active.
                | **isConfidential** (bool) : [optional] Whether identity is confidential.
                | **name** (string) : [optional] Normalized publisher name. NULL when isConfidential is true.
                | **publisherId** (string) : [required] The unique identifier of the publisher (Long serialized as String).
                | **publisherOwnerId** (string) : [optional] The identifier of the company that owns this publisher's content rights.
                | **rootDomain** (string) : [optional] Root domain from ads.txt. PSL+1 root. NULL for app-only publishers.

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
