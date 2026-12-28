from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class DealAdvertiserAccesses(Client):
    r"""
    DealAdvertiserAccesses(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealAdvertiserAccesses endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/dealAdvertiserAccesses', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_deal_advertiser_accesses(self, **kwargs) -> ApiResponse:
        r"""
        create_deal_advertiser_accesses(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Deal Advertiser Accesses (operationId: CreateDealAdvertiserAccess)

        Create a deal advertiser access record with a strategy (ALLOW or BLOCK)

        Request Body [Required]
            | **dealAdvertiserAccesses** (list<DealAdvertiserAccessCreate>) : [required] 1..1 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                | **strategy** (AdvertiserAccessStrategy) : [required] Enum [ ALLOW, BLOCK ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, RESOURCE_ID_NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealAdvertiserAccessMultiStatusSuccess>) : [optional] 0..1 items
                | **dealAdvertiserAccess** (DealAdvertiserAccess) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                    | **createdDateTime** (string) : [optional] date-time Timestamp when the access record was first created.
                    | **dealAdvertiserAccessId** (string) : [required] A unique identifier for the access record.
                    | **lastUpdatedDateTime** (string) : [optional] date-time Timestamp when the access record was last modified.
                    | **strategy** (AdvertiserAccessStrategy) : [required] Enum [ ALLOW, BLOCK ]
                | **index** (int) : [required] range 0..0 int32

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

    @sp_endpoint('/adsApi/v1/delete/dealAdvertiserAccesses', method='POST', headers=['Amazon-Ads-AccountId'])
    def delete_deal_advertiser_accesses(self, **kwargs) -> ApiResponse:
        r"""
        delete_deal_advertiser_accesses(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete Deal Advertiser Accesses (operationId: DeleteDealAdvertiserAccess)

        Delete a deal advertiser access record and all associated entries

        Request Body [Required]
            | **dealAdvertiserAccessIds** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, RESOURCE_ID_NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealAdvertiserAccessMultiStatusSuccess>) : [optional] 0..1 items
                | **dealAdvertiserAccess** (DealAdvertiserAccess) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                    | **createdDateTime** (string) : [optional] date-time Timestamp when the access record was first created.
                    | **dealAdvertiserAccessId** (string) : [required] A unique identifier for the access record.
                    | **lastUpdatedDateTime** (string) : [optional] date-time Timestamp when the access record was last modified.
                    | **strategy** (AdvertiserAccessStrategy) : [required] Enum [ ALLOW, BLOCK ]
                | **index** (int) : [required] range 0..0 int32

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

    @sp_endpoint('/adsApi/v1/retrieve/dealAdvertiserAccesses', method='POST', headers=['Amazon-Ads-AccountId'])
    def retrieve_deal_advertiser_accesses(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_deal_advertiser_accesses(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve Deal Advertiser Accesses (operationId: RetrieveDealAdvertiserAccess)

        Retrieve a deal advertiser access record by ID

        Request Body [Required]
            | **dealAdvertiserAccessIds** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, RESOURCE_ID_NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealAdvertiserAccessMultiStatusSuccess>) : [optional] 0..1 items
                | **dealAdvertiserAccess** (DealAdvertiserAccess) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                    | **createdDateTime** (string) : [optional] date-time Timestamp when the access record was first created.
                    | **dealAdvertiserAccessId** (string) : [required] A unique identifier for the access record.
                    | **lastUpdatedDateTime** (string) : [optional] date-time Timestamp when the access record was last modified.
                    | **strategy** (AdvertiserAccessStrategy) : [required] Enum [ ALLOW, BLOCK ]
                | **index** (int) : [required] range 0..0 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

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
