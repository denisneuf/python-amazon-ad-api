from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class DealAdvertiserAccessEntries(Client):
    r"""
    DealAdvertiserAccessEntries(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealAdvertiserAccessEntries endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/dealAdvertiserAccessEntries', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_deal_advertiser_access_entries(self, **kwargs) -> ApiResponse:
        r"""
        create_deal_advertiser_access_entries(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Deal Advertiser Access Entries (operationId: CreateDealAdvertiserAccessEntry)

        Add advertisers to a deal advertiser access list

        Request Body [Required]
            | **dealAdvertiserAccessEntries** (list<DealAdvertiserAccessEntryCreate>) : [required] 1..20 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserId** (string) : [required] Reference to the advertiser granted or denied access.
                | **dealAdvertiserAccessId** (string) : [required] Reference to the associated deal advertiser access record.

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..20 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, RESOURCE_ID_NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealAdvertiserAccessEntryMultiStatusSuccess>) : [optional] 0..20 items
                | **dealAdvertiserAccessEntry** (DealAdvertiserAccessEntry) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserId** (string) : [required] Reference to the advertiser granted or denied access.
                    | **dealAdvertiserAccessEntryId** (string) : [required] A unique identifier for this access entry.
                    | **dealAdvertiserAccessId** (string) : [required] Reference to the associated deal advertiser access record.
                | **index** (int) : [required] range 0..19 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/delete/dealAdvertiserAccessEntries', method='POST', headers=['Amazon-Ads-AccountId'])
    def delete_deal_advertiser_access_entries(self, **kwargs) -> ApiResponse:
        r"""
        delete_deal_advertiser_access_entries(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete Deal Advertiser Access Entries (operationId: DeleteDealAdvertiserAccessEntry)

        Remove advertisers from a deal advertiser access list

        Request Body [Required]
            | **dealAdvertiserAccessEntryIds** (list<string>) : [required] 1..20 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..20 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, RESOURCE_ID_NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealAdvertiserAccessEntryMultiStatusSuccess>) : [optional] 0..20 items
                | **dealAdvertiserAccessEntry** (DealAdvertiserAccessEntry) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserId** (string) : [required] Reference to the advertiser granted or denied access.
                    | **dealAdvertiserAccessEntryId** (string) : [required] A unique identifier for this access entry.
                    | **dealAdvertiserAccessId** (string) : [required] Reference to the associated deal advertiser access record.
                | **index** (int) : [required] range 0..19 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/query/dealAdvertiserAccessEntries', method='POST', headers=['Amazon-Ads-AccountId'])
    def query_deal_advertiser_access_entries(self, **kwargs) -> ApiResponse:
        r"""
        query_deal_advertiser_access_entries(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Deal Advertiser Access Entries (operationId: QueryDealAdvertiserAccessEntry)

        Query advertiser entries for a deal advertiser access record

        Request Body [Required]
            | **adProductFilter** (DealAdvertiserAccessEntryAdProductFilter) : [optional]
                | **include** (list<AdProduct>) : [required] 1..1 items Enum [ AMAZON_DSP ]
            | **dealAdvertiserAccessIdFilter** (DealAdvertiserAccessEntryDealAdvertiserAccessIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1 items
            | **maxResults** (int) : [optional] default 50 range 1..100 int32
            | **nextToken** (string) : [optional]

        Returns
            ApiResponse (200)

            | **dealAdvertiserAccessEntries** (list<DealAdvertiserAccessEntry>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserId** (string) : [required] Reference to the advertiser granted or denied access.
                | **dealAdvertiserAccessEntryId** (string) : [required] A unique identifier for this access entry.
                | **dealAdvertiserAccessId** (string) : [required] Reference to the associated deal advertiser access record.
            | **nextToken** (string) : [optional]
            | **totalResults** (int) : [optional] int32

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit, inventory_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
