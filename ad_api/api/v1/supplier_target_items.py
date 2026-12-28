from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierTargetItems(Client):
    r"""
    SupplierTargetItems(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierTargetItems endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/query/supplierTargetItems', method='POST', headers=['Amazon-Ads-AccountId'])
    def query_supplier_target_items(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_target_items(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierTargetItems (operationId: QuerySupplierTargetItem)

        Fetch supplier target items. idFilter takes up to 500 ids, with a limit of 50 for CONTENT_CATEGORY, for every target type when supplierProposalDestinationIdFilter names the Netflix destination, and for every target type except AUDIENCE when it names the AdX destination. Above 50 ids these return a 400.

        Request Body [Required]
            | **adProductFilter** (SupplierTargetItemAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **categoryFilter** (SupplierTargetItemCategoryFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **countriesFilter** (SupplierTargetItemCountryCodeFilter) : [optional]
                | **include** (list<CountryCode>) : [required] Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 1..10 items
            | **idFilter** (SupplierTargetItemIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..500 items
            | **maxResults** (int) : [optional] default 20 range 1..500 int32
            | **nameFilter** (SupplierTargetItemNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (SupplierTargetItemNameFilterType) : [required] Enum [ BROAD_MATCH ]
            | **nextToken** (string) : [optional]
            | **sort** (list<SupplierTargetItemSortOption>) : [optional] 0..1 items
                | **by** (SupplierTargetItemSortOptionsFields) : [required] Specify which field to order by. name: ASCENDING,DESCENDING. Enum [ name ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **supplierAdProductIdFilter** (SupplierTargetItemSupplierAdProductIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1 items
            | **supplierProposalDestinationIdFilter** (SupplierTargetItemSupplierProposalDestinationIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
            | **supplierTargetTypeFilter** (SupplierTargetItemSupplierTargetTypeFilter) : [required]
                | **include** (list<SupplierTargetType>) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ] 1..12 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierTargetItems** (list<SupplierTargetItem>) : [optional] 0..500 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **category** (list<string>) : [optional] Categories for this targeting item. 0..49 items
                | **countries** (list<CountryCode>) : [optional] Countries where this targeting item is available. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **description** (string) : [optional] Description of the targeting item.
                | **id** (string) : [required] Unique identifier for the targeting item.
                | **name** (string) : [required] Name of the targeting item.
                | **supplierAdProductId** (string) : [optional] The supplier ad product associated with this targeting item.
                | **supplierProposalDestinationId** (string) : [optional] Supplier proposal destination identifier.
                | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
            | **totalResults** (int) : [optional] int32

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
