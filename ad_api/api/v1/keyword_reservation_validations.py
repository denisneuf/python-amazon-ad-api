from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class KeywordReservationValidations(Client):
    r"""
    KeywordReservationValidations(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified KeywordReservationValidations endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/keywordReservationValidations/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_keyword_reservation_validations(self, **kwargs) -> ApiResponse:
        r"""
        create_keyword_reservation_validations(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create KeywordReservationValidations (operationId: SBCreateKeywordReservationValidation)

        Validate keyword reservation

        Request Body [Required]
            | **keywordReservationValidations** (list<SBKeywordReservationValidationCreate>) : [optional] 1..1000 items
                | **keyword** (string) : [required] Keyword to be validated.

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1000 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] BAD_REQUEST: The request is not valid considering the documented schema.; CONTENT_TOO_LARGE: The request is too large. Consider splitting it into multiple requests.; DATE_CANNOT_BE_IN_PAST: Update the date to be in the future.; DATE_CANNOT_BE_NULL: Update the date.; DATE_TOO_SOON: Update the date to be further in the future.; DUPLICATE_FIELD_VALUE_FOUND: Multiple resources share the non-unique field values. Remove the non-unique field value.; DUPLICATE_RESOURCE_ID_FOUND: Multiple resources share the same ID. Remove the duplicate ID.; DURATION_TOO_SHORT: Update the length to be within the required range.; FEATURE_DISCONTINUED: Feature has been discontinued.; FIELD_SIZE_IS_ABOVE_MAXIMUM_LIMIT: Update the value to be within the required range.; FIELD_SIZE_IS_BELOW_MINIMUM_LIMIT: Update the value to be within the required range.; FIELD_SIZE_IS_OUT_OF_RANGE: Update the value to be within the required range.; FIELD_VALUE_CANNOT_EDIT: Field value cannot be edited.; FIELD_VALUE_CONTAINS_BLOCKLISTED_WORDS: Update the request with the required information for this resource.; FIELD_VALUE_CONTAINS_INVALID_CHARACTERS: Remove the invalid characters and try again.; FIELD_VALUE_IS_ABOVE_MAXIMUM_LIMIT: Update the value to be within the required range.; FIELD_VALUE_IS_BELOW_MINIMUM_LIMIT: Update the value to be within the required range.; FIELD_VALUE_IS_EMPTY: Update the request with the required information for this resource.; FIELD_VALUE_IS_INVALID: Update the request with the required information for this resource.; FIELD_VALUE_IS_NULL: Update the request with the required information for this resource.; FIELD_VALUE_IS_OUT_OF_RANGE: Update the value to be within the required range.; FIELD_VALUE_MISMATCH: Mismatch among resource field values.; FIELD_VALUE_MUST_BE_EMPTY_OR_NULL: Update the request with the required information for this resource.; FIELD_VALUE_NOT_FOUND: Resource specified in the field value not found. Try again with valid value.; FIELD_VALUE_NOT_UNIQUE: Resource field value conflicts with existing resource. Try again with an unique field value.; FORBIDDEN: The caller is not authorized to make the given request.; INTERNAL_ERROR: The server encountered an unexpected condition that prevented it from fulfilling the request.; NOT_FOUND: The requested resource does not exist.; PAYMENT_ISSUE: Payment failed.; PRODUCT_INELIGIBLE: Product is not eligible for advertising. Try again with a valid product.; RESOURCE_DOES_NOT_BELONG_TO_PARENT: Resource does not belong to the specified parent. Try again with a valid parent ID.; RESOURCE_ID_NOT_FOUND: Resource ID not found. Try again with valid ID.; RESOURCE_IS_EMPTY: Update the request with the required information for this resource.; RESOURCE_IS_IN_TERMINAL_STATE: Resource is in terminal state.; RESOURCE_IS_NULL: Update the request with the required information for this resource.; TOO_MANY_REQUESTS: There have been too many requests, please slow down your call rate.; TOTAL_RESOURCE_LIMIT_EXCEEDED: Too many resources. Remove resources and try again.; UNAUTHORIZED: The request lacks the necessary credentials.; UNSUPPORTED_MARKETPLACE: Marketplace not supported. Try again with a supported marketplace. Enum [ BAD_REQUEST, CONTENT_TOO_LARGE, DATE_CANNOT_BE_IN_PAST, DATE_CANNOT_BE_NULL, DATE_TOO_SOON, DUPLICATE_FIELD_VALUE_FOUND, DUPLICATE_RESOURCE_ID_FOUND, DURATION_TOO_SHORT, FEATURE_DISCONTINUED, FIELD_SIZE_IS_ABOVE_MAXIMUM_LIMIT, FIELD_SIZE_IS_BELOW_MINIMUM_LIMIT, FIELD_SIZE_IS_OUT_OF_RANGE, FIELD_VALUE_CANNOT_EDIT, FIELD_VALUE_CONTAINS_BLOCKLISTED_WORDS, FIELD_VALUE_CONTAINS_INVALID_CHARACTERS, FIELD_VALUE_IS_ABOVE_MAXIMUM_LIMIT, FIELD_VALUE_IS_BELOW_MINIMUM_LIMIT, FIELD_VALUE_IS_EMPTY, FIELD_VALUE_IS_INVALID, FIELD_VALUE_IS_NULL, FIELD_VALUE_IS_OUT_OF_RANGE, FIELD_VALUE_MISMATCH, FIELD_VALUE_MUST_BE_EMPTY_OR_NULL, FIELD_VALUE_NOT_FOUND, FIELD_VALUE_NOT_UNIQUE, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, PAYMENT_ISSUE, PRODUCT_INELIGIBLE, RESOURCE_DOES_NOT_BELONG_TO_PARENT, RESOURCE_ID_NOT_FOUND, RESOURCE_IS_EMPTY, RESOURCE_IS_IN_TERMINAL_STATE, RESOURCE_IS_NULL, TOO_MANY_REQUESTS, TOTAL_RESOURCE_LIMIT_EXCEEDED, UNAUTHORIZED, UNSUPPORTED_MARKETPLACE ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..999 int32
            | **success** (list<SBKeywordReservationValidationMultiStatusSuccess>) : [optional] 0..1000 items
                | **index** (int) : [required] range 0..999 int32
                | **keywordReservationValidation** (SBKeywordReservationValidation) : [required]
                    | **isReservable** (bool) : [required] Whether the keyword can be reserved or not.
                    | **keyword** (string) : [required] Keyword to be validated.
                    | **keywordReservationValidationId** (string) : [required] The identifier of the KeywordReservationValidation.
                    | **reservationRejectedReason** (string) : [optional] Reason why the keyword cannot be reserved. It is present only when isReservable is false.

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
