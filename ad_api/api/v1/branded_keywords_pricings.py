from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class BrandedKeywordsPricings(Client):
    @sp_endpoint('/adsApi/v1/create/brandedKeywordsPricings/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_sb_branded_keywords_pricings(self, **kwargs) -> ApiResponse:
        r"""
        create_sb_branded_keywords_pricings(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Branded Keywords Pricing
        (operationId: SBCreateBrandedKeywordsPricing)
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
