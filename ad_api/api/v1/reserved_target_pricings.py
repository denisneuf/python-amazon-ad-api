from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class ReservedTargetPricings(Client):
    r"""
    ReservedTargetPricings(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified ReservedTargetPricings endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/reservedTargetPricings/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_reserved_target_pricings(self, **kwargs) -> ApiResponse:
        r"""
        create_reserved_target_pricings(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create ReservedTargetPricings (operationId: SBAdsApiv1CreateReservedTargetPricing)

        Create reservedTarget pricing

        Request Body [Required]
            | **reservedTargetPricings** (list<SBReservedTargetPricingCreate>) : [required] 1..10 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, CONTENT_TOO_LARGE, DATE_CANNOT_BE_IN_PAST, DATE_CANNOT_BE_NULL, DATE_TOO_SOON, DUPLICATE_FIELD_VALUE_FOUND, DUPLICATE_RESOURCE_ID_FOUND, DURATION_TOO_SHORT, FEATURE_DISCONTINUED, FIELD_SIZE_IS_ABOVE_MAXIMUM_LIMIT, FIELD_SIZE_IS_BELOW_MINIMUM_LIMIT, FIELD_SIZE_IS_OUT_OF_RANGE, FIELD_VALUE_CANNOT_EDIT, FIELD_VALUE_CONTAINS_BLOCKLISTED_WORDS, FIELD_VALUE_CONTAINS_INVALID_CHARACTERS, FIELD_VALUE_IS_ABOVE_MAXIMUM_LIMIT, FIELD_VALUE_IS_BELOW_MINIMUM_LIMIT, FIELD_VALUE_IS_EMPTY, FIELD_VALUE_IS_INVALID, FIELD_VALUE_IS_NULL, FIELD_VALUE_IS_OUT_OF_RANGE, FIELD_VALUE_MISMATCH, FIELD_VALUE_MUST_BE_EMPTY_OR_NULL, FIELD_VALUE_NOT_FOUND, FIELD_VALUE_NOT_UNIQUE, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, PAYMENT_ISSUE, PRODUCT_INELIGIBLE, RESOURCE_DOES_NOT_BELONG_TO_PARENT, RESOURCE_ID_NOT_FOUND, RESOURCE_IS_EMPTY, RESOURCE_IS_IN_TERMINAL_STATE, RESOURCE_IS_NULL, TOO_MANY_REQUESTS, TOTAL_RESOURCE_LIMIT_EXCEEDED, UNAUTHORIZED, UNSUPPORTED_MARKETPLACE ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..999 int32
            | **success** (list<SBReservedTargetPricingMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9 int32
                | **reservedTargetPricing** (SBReservedTargetPricing) : [required]
                    | **targetPricingId** (string) : [required] A unique identifier for the reserved target pricing.

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, advertiser_campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
