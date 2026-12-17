"""Audience Create - /dsp/audiences.

Contract: ADSP Audiences 3.0 (ADSPAudiences_prod_3p.json)
One operation: DspAudienceCreate (POST /dsp/audiences)

Request media type: ``application/vnd.dspaudiences.v1+json``
Response media type: ``application/vnd.dspaudiencesresponse.v1+json`` (207 Multi-Status)
Error media type: ``application/vnd.dspaudienceserror.v1+json``

Required headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``
Optional: ``advertiserId`` (query, required), ``Amazon-Advertising-API-ClientId`` (added by client)
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAudienceCreate(Client):
    r"""Audience Create - /dsp/audiences

    Contract: ADSP Audiences 3.0 (ADSPAudiences_prod_3p.json)
    Single operation: ``DspAudienceCreate`` (POST /dsp/audiences)

    Creates one or more DSP targeting audiences from audience definitions.
    Request and response use **different** vendor media types:
    - Request: ``application/vnd.dspaudiences.v{version}+json``
    - Response: ``application/vnd.dspaudiencesresponse.v{version}+json``
    - Error: ``application/vnd.dspaudienceserror.v{version}+json``

    Requires ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId`` headers.
    Required query param: ``advertiserId`` (DSP advertiser / Rodeo Entity ID).
    ``Amazon-Advertising-API-ClientId`` is sent by client automatically.
    Returns ``207`` Multi-Status with per-audience success/error arrays.
    """

    @sp_endpoint('/dsp/audiences', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_audiences(self, advertiserId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates DSP targeting audiences for an advertiser.

        Keyword Args
            - **advertiserId** (str): The DSP advertiser ID (Rodeo Entity ID), query parameter (required)
            - **version** (str): Media type version (default: "1") [optional]
            - **body** (list[dict]): Array of audience create request items (required)

              Each item (DspAudienceCreateRequestItem):

              - **audienceType** (str): Audience type. Enum:
                ``ADD_TO_CART``, ``PRODUCT_PURCHASES``, ``PRODUCT_SEARCH``,
                ``PRODUCT_SIMS``, ``PRODUCT_VIEWS``, ``SUBSCRIBE_AND_SAVE``,
                ``WHOLE_FOODS_MARKET_PURCHASES``. [required]
              - **name** (str): Audience name, 1-128 characters. [required]
              - **description** (str): Audience description, 1-1000 characters. [required]
              - **idempotencyKey** (str): Unique UUID for this request. [required]
              - **lookback** (int): Lookback window in days. Constraints by audienceType:
                PRODUCT_PURCHASES: 1-365, PRODUCT_VIEWS: 1-90, PRODUCT_SEARCH: 1-90,
                PRODUCT_SIMS: 1-90, WHOLE_FOODS_MARKET_PURCHASES: 1-365, ADD_TO_CART: 1-90,
                SUBSCRIBE_AND_SAVE: 1 (fixed). [required]
              - **country** (str): ISO Alpha-2 country code (required for Global Advertising accounts).
                Enum: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT, JP, MX, NL, PL, SA, SE, SG, TR, US, ZA. [optional]
              - **rules** (list[dict]): Array of rule objects (min 1, max 1).
                Each rule: **attributeType** (str, ASIN), **attributeValues** (list[str]). [required]

        Returns
            ApiResponse: ``207`` Multi-Status with DspAudienceResponse.

            Response schema (application/vnd.dspaudiencesresponse.v{version}+json):

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **success**
                 - list[object]
                 - Successfully created audiences. Each: audienceId (str), idempotencyKey (str), index (int)
               * - **error**
                 - list[object]
                 - Failed creations. Each: idempotencyKey (str), index (int), message (str), errors (list)
               * - **requestId**
                 - str
                 - Request identifier

        Error responses:
            ``400`` application/vnd.dspaudienceserror.v{version}+json (Malformed JSON / bad request)
            ``403`` application/vnd.dspaudienceserror.v{version}+json (Unauthorized Access)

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