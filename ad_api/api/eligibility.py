from ad_api.base import Client, sp_endpoint, ApiResponse, Utils
import logging


class Eligibility(Client):
    r"""Product and program eligibility for Amazon ads.

    ReasonCode enum (from contract Eligibility_prod_3p.json) includes:
    ACCOUNT_SUSPENDED, ADS_TERMS_NOT_ACCEPTED, ADVERTISER_TYPE_NOT_SUPPORTED,
    ADVERTISING_ACCOUNT_NOT_FOUND, AMAZON_BUSINESS_EXCLUSIVE_CAMPAIGN_NOT_ELIGIBLE,
    AMAZON_HAUL_EXCLUSIVE_CAMPAIGN_NOT_ELIGIBLE,
    AMAZON_MARKETING_CLOUD_ON_DEMAND_NOT_ELIGIBLE,
    AUTONOMOUS_CAMPAIGNS_FEATURE_NOT_ELIGIBLE, BILLED_TO_MANAGER_ACCOUNT,
    BILLING_ACCOUNT_NOT_FOUND, BILL_TO_CC, BLOCKED,
    BRANDED_CONVERSATION_BRIEFS_FEATURE_NOT_ELIGIBLE, BUSINESS_ADDRESS_REQUIRED,
    BUSINESS_NOT_VERIFIED, BUSINESS_THRESHOLDS_NOT_MET,
    DIRECT_TO_CONSUMER_OWNER_TAG_ID_NOT_FOUND,
    DIRECT_TO_CONSUMER_SUBSCRIPTION_NOT_FOUND, DSP_NOT_REQUESTED,
    DSP_PENDING_SETUP, DSP_PENDING_TERMS, DSP_REQUEST_PENDING,
    DSP_REQUEST_REJECTED, DVA_BUSINESS_VERIFICATION_NOT_COMPLETE,
    DYNAMIC_PRODUCT_SETS_CAMPAIGN_FEATURE_NOT_ELIGIBLE,
    EXPERT_CAMPAIGNS_FEATURE_NOT_ELIGIBLE, EXPIRED_PAYMENT_METHOD,
    GEO_GATED_CAMPAIGN_FEATURE_NOT_ELIGIBLE, GLOBAL_ACCOUNT_ALREADY_EXISTS,
    GLOBAL_AUTO_SCALING_CAMPAIGNS_NOT_ELIGIBLE, GLOBAL_CAMPAIGNS_NOT_ELIGIBLE,
    KDP_AUTHOR_NOT_ELIGIBLE, MTA_NOT_ELIGIBLE, MULTIPLE_BILLING_PROFILES_FOUND,
    NOT_BRAND_REPRESENTATIVE, NOT_LAUNCHED_IN_MARKETPLACE,
    NOT_SETUP_FOR_DSP, NO_BILLING_PROFILES_FOUND, NO_BRAND_RELATIONS,
    NO_TACTIC_ENABLED, PAYMENT_METHOD_NOT_FOUND, PAYMENT_METHOD_NOT_VALID,
    PAYMENT_PROFILE_NOT_FOUND, PREPAY_BALANCE_TOO_LOW, RO_BALANCE_TOO_LOW,
    SMART_CAMPAIGNS_FEATURE_NOT_ELIGIBLE, STOCK_FILTER_CAMPAIGN_FEATURE_NOT_ELIGIBLE,
    SUBSCRIPTION_NOT_FOUND, TAX_INFO_NOT_COMPLETE,
    UNBRANDED_RESERVATIONS_FEATURE_NOT_ELIGIBLE, UNKNOWN, VETTING_FAILURE
    """

    @sp_endpoint('/eligibility/product/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def get_eligibility(self, **kwargs) -> ApiResponse:
        r"""
        get_eligibility(body: (dict, str)) -> ApiResponse

        Product eligibility for a set of ASINs. Only products sold by the
        merchant behind the profile are accepted. The request carries ASINs,
        but several SKUs may come back for one ASIN, and an ineligible
        product comes back with the reasons rather than being left out.

        body: | REQUIRED
            '**adType**': *string* [dsp, sb, sd, sp] default sp
            '**productDetailsList**': list of {asin, sku}
            '**locale**': *string*
        """
        body = Utils.convert_body(kwargs.pop('body'), wrap=False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/eligibility/product/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def get_eligibility_assistant(self, asin_list: list, sku_list: list = None,
                                  ad_type: str = 'sp', locale: str = 'en-GB',
                                  **kwargs) -> ApiResponse:
        r"""
        get_eligibility_assistant(asin_list, sku_list=None, ad_type='sp', locale='en-GB')

        Builds the body for get_eligibility from plain lists.

        sku_list is optional. When given it must be a list of the same length
        as asin_list, so each entry pairs by position; a mismatch raises here
        rather than sending a body the service will refuse.
        """

        if not asin_list:
            raise ValueError('asin_list is empty; at least one ASIN is required')

        if sku_list is not None:
            if not isinstance(sku_list, list):
                raise TypeError(
                    'sku_list must be a list or None, got %s' % type(sku_list).__name__
                )
            if len(sku_list) != len(asin_list):
                raise ValueError(
                    'asin_list and sku_list must have the same length: %d != %d'
                    % (len(asin_list), len(sku_list))
                )

        details = []

        for index, asin in enumerate(asin_list):
            entry = {'asin': asin}
            if sku_list is not None:
                entry['sku'] = sku_list[index]
            details.append(entry)

        body = {'adType': ad_type, 'productDetailsList': details, 'locale': locale}

        logging.debug('get_eligibility_assistant body: %s', body)

        return self.get_eligibility(body=body, **kwargs)

    @sp_endpoint('/eligibility/programs', method='POST', headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_program_eligibility(self, **kwargs) -> ApiResponse:
        r"""
        get_program_eligibility(body: dict) -> ApiResponse

        Account level eligibility for the Amazon ad programs, not for a
        product: Sponsored Products, Sponsored Brands, Sponsored Display,
        Stores, DirectToConsumer, Amazon Attribution and the rest.

        Two media types are declared: application/json is the default shape, with
        skipChecks, and application/vnd.programeligibility.v2+json is the v2 one,
        with maxResults and nextToken. Pass media_type='v2' for the paginated one.
        """

        media_type = kwargs.pop('media_type', None)

        if media_type == 'v2':
            content_type = 'application/vnd.programeligibility.v2+json'
        else:
            content_type = 'application/json'

        headers = {'Content-Type': content_type, 'Accept': 'application/json'}

        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), wrap=False),
            params=kwargs,
            headers=headers,
        )
