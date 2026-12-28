from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class DealPreferences(Client):
    r"""
    DealPreferences(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealPreferences endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/dealPreferences', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_deal_preferences(self, **kwargs) -> ApiResponse:
        r"""
        create_deal_preferences(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Deal Preferences (operationId: CreateDealPreference)

        Creates one or more deal preferences for a DSP advertiser account.

        Request Body [Required]
            | **dealPreferences** (list<DealPreferenceCreate>) : [required] 1..20 items
                | **dealPreferenceTargets** (list<CreateDealPreferenceTarget>) : [optional] The targeting settings inherited by deals created under this advertiser account. Targets with the same groupId are combined with OR logic; different groupIds are combined with AND logic. Targets with negative set to true are excluded. 0..20 items
                    | **groupId** (string) : [required] The string identifying a group of targets. Targets sharing the same groupId are combined with OR logic. Different groupIds are combined with AND logic. If absent, the target is treated as its own implicit group (ANDed with all other groups).
                    | **negative** (bool) : [required] Indicates whether this target is negative (excluded). If not present, defaults to false (inclusive).
                    | **supplierPublisherId** (string) : [optional] The publisher that owns the target item. nullable
                    | **supplierTargetDestinationId** (string) : [required] The supplier destination for this target (e.g., AmazonMedia, AmazonSP, AdX).
                    | **supplierTargetItemId** (string) : [required] The specific target item to include or exclude.
                    | **supplierTargetType** (SupplierTargetType) : [required] Enum [ CONTENT_CATEGORY ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..20 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..19 int32
            | **success** (list<DealPreferenceMultiStatusSuccess>) : [optional] 0..20 items
                | **dealPreference** (DealPreference) : [required]
                    | **advertiserAccountId** (string) : [required] The advertiser account that owns this deal preference.
                    | **creationDateTime** (string) : [required] The date and time the deal preference was created. date-time
                    | **dealPreferenceId** (string) : [required] Unique identifier for the deal preference.
                    | **dealPreferenceTargets** (list<DealPreferenceTarget>) : [optional] The targeting settings inherited by deals created under this advertiser account. Targets with the same groupId are combined with OR logic; different groupIds are combined with AND logic. Targets with negative set to true are excluded. 0..20 items
                        | **groupId** (string) : [required] The string identifying a group of targets. Targets sharing the same groupId are combined with OR logic. Different groupIds are combined with AND logic. If absent, the target is treated as its own implicit group (ANDed with all other groups).
                        | **negative** (bool) : [required] Indicates whether this target is negative (excluded). If not present, defaults to false (inclusive).
                        | **supplierPublisherId** (string) : [optional] The publisher that owns the target item.
                        | **supplierTargetDestinationId** (string) : [required] The supplier destination for this target (e.g., AmazonMedia, AmazonSP, AdX).
                        | **supplierTargetItemId** (string) : [required] The specific target item to include or exclude.
                        | **supplierTargetType** (SupplierTargetType) : [required] Enum [ CONTENT_CATEGORY ]
                    | **lastUpdatedDateTime** (string) : [required] The date and time the deal preference was last updated. date-time
                | **index** (int) : [required] range 0..19 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/dealPreferences', method='GET', headers=['Amazon-Ads-AccountId'])
    def list_deal_preferences(self, **kwargs) -> ApiResponse:
        r"""
        list_deal_preferences() -> ApiResponse

        Amazon Ads API v1 - List Deal Preferences (operationId: ListDealPreference)

        Lists deal preferences for a DSP advertiser account.

        Query parameters
            | **nextToken** (string) : [optional]
            | **maxResults** (int) : [optional] default 100 range 1..100 int32

        Request Body
            No request body.

        Returns
            ApiResponse (200)

            | **dealPreferences** (list<DealPreference>) : [optional] 0..100 items
                | **advertiserAccountId** (string) : [required] The advertiser account that owns this deal preference.
                | **creationDateTime** (string) : [required] The date and time the deal preference was created. date-time
                | **dealPreferenceId** (string) : [required] Unique identifier for the deal preference.
                | **dealPreferenceTargets** (list<DealPreferenceTarget>) : [optional] The targeting settings inherited by deals created under this advertiser account. Targets with the same groupId are combined with OR logic; different groupIds are combined with AND logic. Targets with negative set to true are excluded. 0..20 items
                    | **groupId** (string) : [required] The string identifying a group of targets. Targets sharing the same groupId are combined with OR logic. Different groupIds are combined with AND logic. If absent, the target is treated as its own implicit group (ANDed with all other groups).
                    | **negative** (bool) : [required] Indicates whether this target is negative (excluded). If not present, defaults to false (inclusive).
                    | **supplierPublisherId** (string) : [optional] The publisher that owns the target item.
                    | **supplierTargetDestinationId** (string) : [required] The supplier destination for this target (e.g., AmazonMedia, AmazonSP, AdX).
                    | **supplierTargetItemId** (string) : [required] The specific target item to include or exclude.
                    | **supplierTargetType** (SupplierTargetType) : [required] Enum [ CONTENT_CATEGORY ]
                | **lastUpdatedDateTime** (string) : [required] The date and time the deal preference was last updated. date-time
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            campaign_view, campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)
