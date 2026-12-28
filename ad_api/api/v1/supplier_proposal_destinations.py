from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierProposalDestinations(Client):
    r"""
    SupplierProposalDestinations(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierProposalDestinations endpoints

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
    @sp_endpoint('/adsApi/v1/query/supplierProposalDestinations', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_supplier_proposal_destinations(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_proposal_destinations(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierProposalDestinations (operationId: QuerySupplierProposalDestination)

        Query supplier proposal destinations

        Request Body [Optional]
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **nextToken** (string) : [optional]
            | **sort** (list<SupplierProposalDestinationSortOption>) : [optional] 0..1 items
                | **by** (SupplierProposalDestinationSortOptionsFields) : [required] Specify which field to order by. supplierProposalDestinationName: ASCENDING,DESCENDING. Enum [ supplierProposalDestinationName ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **supplierProposalDestinationIdFilter** (SupplierProposalDestinationSupplierProposalDestinationIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **supplierProposalDestinationNameFilter** (SupplierProposalDestinationSupplierProposalDestinationNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierProposalDestinations** (list<SupplierProposalDestination>) : [optional] 0..100 items
                | **countries** (list<CountryCode>) : [optional] The list of ISO 3166-1 alpha-2 formatted country codes allowed for the supplier proposal destination. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **description** (string) : [optional] The description of the supplier proposal destination.
                | **supplierProposalDestinationId** (string) : [required] The identifier ID for this supplier proposal destination.
                | **supplierProposalDestinationName** (string) : [required] The name for the supplier proposal destination.
            | **totalResults** (int) : [optional] int32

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
        body = kwargs.pop('body', None)
        return self._request(
            kwargs.pop('path'),
            params=kwargs,
            headers=headers,
            **({'data': Utils.convert_body(body, False)} if body is not None else {})
        )
