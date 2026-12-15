"""Audience Create /dsp/audiences.

Contract: ADSP Audiences 3.0 (ADSPAudiences_prod_3p.json)
One operation: DspAudienceCreate (POST /dsp/audiences)

Request media type: ``application/vnd.dspaudiences.v1+json``
Response media type: ``application/vnd.dspaudiencesresponse.v1+json`` (207 Multi-Status)
Error media type: ``application/vnd.dspaudienceserror.v1+json``

Required headers: ``Amazon-Advertising-API-ClientId``, ``advertiserId`` (query, required)
Optional headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAudienceCreate(Client):
    r"""Audience Create - /dsp/audiences

    Contract: ADSP Audiences 3.0 (ADSPAudiences_prod_3p.json)
    Single operation: ``DspAudienceCreate`` (POST /dsp/audiences)

    Creates one or more DSP targeting audiences from audience definitions.
    Request and response use **different** vendor media types:
    - Request: ``application/vnd.dspaudiences.v1+json``
    - Response: ``application/vnd.dspaudiencesresponse.v1+json``
    - Error: ``application/vnd.dspaudienceserror.v1+json``

    Requires ``Amazon-Advertising-API-ClientId`` header and ``advertiserId`` query param.
    Optional: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``.
    Returns ``207`` Multi-Status with per-audience success/error arrays.
    """

    @sp_endpoint('/dsp/audiences', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def create_audiences(self, advertiserId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates DSP targeting audiences for an advertiser.

        Operation ID: ``DspAudienceCreate``

        Query Parameters
            advertiserId (str, required): The DSP advertiser ID (Rodeo Entity ID).

        Request Body (application/vnd.dspaudiences.v1+json, required)
            Array of DspAudienceCreateRequestItem objects (max 1 per batch):
            - audienceType (str, required): Enum - ADD_TO_CART, PRODUCT_PURCHASES,
              PRODUCT_SEARCH, PRODUCT_SIMS, PRODUCT_VIEWS, SUBSCRIBE_AND_SAVE,
              WHOLE_FOODS_MARKET_PURCHASES.
            - name (str, required): Audience name, 1-128 chars.
            - description (str, required): Audience description, 1-1000 chars.
            - idempotencyKey (str, required): Unique UUID for this request.
            - lookback (int, required): Lookback window in days. Constraints by audienceType:
              PRODUCT_PURCHASES: 1-365, PRODUCT_VIEWS: 1-90, PRODUCT_SEARCH: 1-90,
              PRODUCT_SIMS: 1-90, WHOLE_FOODS_MARKET_PURCHASES: 1-365, ADD_TO_CART: 1-90,
              SUBSCRIBE_AND_SAVE: 1 (fixed).
            - country (str, optional): ISO Alpha-2 country code (required for Global Advertising accounts).
              Enum: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT, JP, MX, NL, PL, SA, SE, SG, TR, US, ZA.
            - rules (list[DspAudienceRule], required): Array of rule objects (min 1, max 1).
              Each rule: attributeType (ASIN), attributeValues (list[str], max varies by type).

        Headers
            Amazon-Advertising-API-ClientId (str, required): Client identifier.
            Amazon-Advertising-API-Scope (str, optional): Profile identifier.
            Amazon-Ads-AccountId (str, optional): Account identifier.
            Content-Type: application/vnd.dspaudiences.v1+json (set automatically)
            Accept: application/vnd.dspaudiencesresponse.v1+json (set automatically)

        Returns
            ApiResponse: ``207`` Multi-Status with DspAudienceResponse.
                - success (list[DspAudienceSuccessItem]): Successfully created audiences.
                  Each: audienceId, idempotencyKey, index.
                - error (list[DspAudienceErrorItem]): Failed creations.
                  Each: idempotencyKey, index, message, errors[].
            Error responses:
                ``400`` DspAudienceError (Malformed JSON / bad request)
                ``403`` DspAudienceError (Unauthorized Access)

        Note
            Global Advertising accounts require the ``country`` field.
            SUBSCRIBE_AND_SAVE has no lookback window; must be 1.
        """
        media_type = 'application/vnd.dspaudiences.v' + version + '+json'
        accept = 'application/vnd.dspaudiencesresponse.v' + version + '+json'
        headers = {'Accept': accept, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        kwargs['advertiserId'] = advertiserId
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)