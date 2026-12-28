from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class BrandedKeywordsPricings(Client):
    r"""
    BrandedKeywordsPricings(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified BrandedKeywordsPricings endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/create/brandedKeywordsPricings/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_sb_branded_keywords_pricings(self, **kwargs) -> ApiResponse:
        r"""
        create_sb_branded_keywords_pricings(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Branded Keywords Pricing (operationId: SBCreateBrandedKeywordsPricing)

        Create brandedKeywords pricing

        Request Body [Required]
            | **brandedKeywordsPricings** (list<SBBrandedKeywordsPricingCreate>) : [optional] 1..10 items
                | **advertisingDealId** (string) : [optional] Identifier of the existing deal to price. Omit when pricing a new deal.
                | **endDateTime** (string) : [required] The end date time for the deal. date-time
                | **keywords** (list<string>) : [required] The list of branded keywords advertiser wants to reserve. 1..1000 items
                | **startDateTime** (string) : [required] The start date time for the deal. date-time

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<SBBrandedKeywordsPricingMultiStatusSuccess>) : [optional] 0..10 items
                | **brandedKeywordsPricing** (SBBrandedKeywordsPricing) : [required]
                    | **advertisingDealId** (string) : [optional] Identifier of the existing deal to price. Omit when pricing a new deal.
                    | **brandedKeywordsPricingId** (string) : [required] A unique identifier for the branded keywords pricing.
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **keywords** (list<string>) : [required] The list of branded keywords advertiser wants to reserve. 1..1000 items
                    | **keywordsPricing** (SBKeywordsPricing) : [optional] The detail of keywords pricing.
                    | **rejectedKeywords** (list<SBRejectedKeyword>) : [optional] The list of branded keywords rejected for reservation by this advertiser. 0..1000 items
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                | **index** (int) : [required] range 0..9; int32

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
