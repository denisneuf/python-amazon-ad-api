from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Audiences(Client):
    r"""Audience Management API - /audiences and /dsp/audiences

    Contract: Audiences 3.0 (Audiences_prod_3p.json)
    Four operations across two functional areas:
    - Audience Discovery (2): listAudiences, fetchTaxonomy at /audiences
    - Audience CRUD (2): DspAudienceDelete, DspAudienceEdit at /dsp/audiences

    Discovery endpoints require ``Amazon-Advertising-API-Scope`` header.
    CRUD endpoints require ``AdvertiserId``, ``Amazon-Advertising-API-Scope``,
    and ``Amazon-Advertising-API-ClientId`` headers.
    ``Amazon-Ads-AccountId`` is optional.
    Uses vendor media type ``application/vnd.dspaudiences.v1+json`` for CRUD operations.
    Response for delete is 207 Multi-Status; edit returns 200.
    """

    @sp_endpoint('/audiences/taxonomy/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_audiences_taxonomy(self, **kwargs) -> ApiResponse:
        r"""
        Returns a list of audience categories for a given category path

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **advertiserId**: *string* (query) The advertiser associated with the advertising account. This parameter is required for the DSP adType, but optional for the SD adType.

        **nextToken**: *string* (query) Token from a previous request. Use in conjunction with the maxResults parameter to control pagination of the returned array.

        **maxResults**: *integer* (query) Sets the maximum number of categories in the returned array. Use in conjunction with the nextToken parameter to control pagination. For example, supplying maxResults=20 with a previously returned token will fetch up to the next 20 items. In some cases, fewer items may be returned. Default value : 250

        **body**: *dict or str* (data) REQUIRED

        .. code-block:: json

            {
                "adType": "DSP",
                "categoryPath": [
                    "string"
                ]
            }

        Returns ApiResponse

        """
        body = Utils.convert_body(kwargs.pop('body'), wrap=False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/audiences/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_audiences(self, **kwargs) -> ApiResponse:
        r"""
        Returns a list of audience segments for an advertiser. The result set can be filtered by providing an array of Filter objects. Each item in the resulting set will match all specified filters.

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **advertiserId**: *string* (query) The advertiser associated with the advertising account. This parameter is required for the DSP adType, but optional for the SD adType.

        **nextToken**: *string* (query) Token from a previous request. Use in conjunction with the maxResults parameter to control pagination of the returned array.

        **maxResults**: *integer* (query) Sets the maximum number of categories in the returned array. Use in conjunction with the nextToken parameter to control pagination. For example, supplying maxResults=20 with a previously returned token will fetch up to the next 20 items. In some cases, fewer items may be returned. Default value : 10

        **body**: *dict or str* (data) REQUIRED
        {

            "adType": **string** Enum [ DSP, SD ]

            "filters": [

                {

                    "field": **string** Field to filter by. Supported enums are 'audienceName', 'category', 'categoryPath' and 'audienceId'. The 'category' enum returns all audiences under a high-level category, whereas the 'categoryPath' enum expects a path of nodes in the taxonomy tree and returns audiences attached directly to the node at the specified path.

                    "values": [

                        **string**

                    ]

                }

            ]

        }

        Returns ApiResponse

        """
        body = Utils.convert_body(kwargs.pop('body'), wrap=False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/dsp/audiences/delete', method='POST',
                 headers=['AdvertiserId', 'Amazon-Advertising-API-Scope', 'Amazon-Advertising-API-ClientId'])
    def delete_audiences(self, **kwargs) -> ApiResponse:
        r"""
        Deletes one or more DSP targeting audiences.

        Operation ID: ``DspAudienceDelete``

        Request Body (application/vnd.dspaudiences.v1+json, required)
            Array of DspAudienceDeleteRequestItem objects (max 1 per batch):
            - audienceId (str, required): The audience identifier to delete.
            - idempotencyKey (str, required): Unique request token, pattern [A-Za-z1-9\-]{1,36}.

        Headers
            AdvertiserId (str, required): DSP Advertiser / Rodeo Entity ID.
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Advertising-API-ClientId (str, required): Client identifier.
            Content-Type: application/vnd.dspaudiences.v1+json (set automatically)
            Accept: application/vnd.dspaudiences.v1+json (set automatically)

        Returns
            ApiResponse: ``207`` Multi-Status with DspAudienceDeleteResponse.
                - success (list[DspAudienceDeleteSuccessItem]): Successfully deleted audiences.
                  Each: audienceId, idempotencyKey, index.
                - failed (list[DspAudienceDeleteErrorItem]): Failed deletions.
                  Each: audienceId, idempotencyKey, index, httpStatusCode, message,
                  requestId, errors[] with errorType, fieldName, message.
            Error responses:
                ``400`` AudienceDeleteAdMutationException, ``401`` AudienceDeleteUnauthorizedException,
                ``403`` AudienceDeleteAccessDeniedException, ``429`` AudienceDeleteThrottlingException,
                ``500`` AudienceDeleteInternalServerException, ``502`` AudienceDeleteBadGatewayException.

        Note
            Only available for audience types: PRODUCT_PURCHASES, PRODUCT_VIEWS,
            PRODUCT_SIMS, PRODUCT_SEARCH, COMBINED_AUDIENCE.
        """
        media_type = 'application/vnd.dspaudiences.v1+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), wrap=False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/audiences/edit', method='PUT',
                 headers=['AdvertiserId', 'Amazon-Advertising-API-Scope', 'Amazon-Advertising-API-ClientId'])
    def edit_audiences(self, **kwargs) -> ApiResponse:
        r"""
        Updates one or more existing DSP targeting audiences.

        Operation ID: ``DspAudienceEdit``

        Request Body (application/vnd.dspaudiences.v1+json, required)
            Array of DspAudienceEditRequestItem objects (max 1 per batch):
            - audienceId (str, required): The audience identifier to update.
            - audienceType (str, required): Enum - PRODUCT_PURCHASES, PRODUCT_VIEWS,
              PRODUCT_SEARCH, PRODUCT_SIMS, WHOLE_FOODS_MARKET_PURCHASES,
              ADD_TO_CART, SUBSCRIBE_AND_SAVE, COMBINED_AUDIENCE.
            - idempotencyKey (str, required): Unique request token, pattern [A-Za-z1-9\-]{1,36}.
            - name (str, optional): Audience name, 1-128 chars.
            - description (str, optional): Audience description, 1-1000 chars.
            - lookback (int, optional): Lookback window in days. Constraints by audienceType:
              PRODUCT_PURCHASES: 1-365, PRODUCT_VIEWS: 1-90, PRODUCT_SEARCH: 1-90,
              PRODUCT_SIMS: 1-90, WHOLE_FOODS_MARKET_PURCHASES: 1-365, ADD_TO_CART: 1-90,
              SUBSCRIBE_AND_SAVE: 1 (fixed).
            - rules (list[DSPAudienceRule], optional): Array of rule objects (min 1, max 1).
              Each rule: attributeType (ASIN), attributeValues (list[str], max varies by type).

        Headers
            AdvertiserId (str, required): DSP Advertiser / Rodeo Entity ID.
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Advertising-API-ClientId (str, required): Client identifier.
            Content-Type: application/vnd.dspaudiences.v1+json (set automatically)
            Accept: application/vnd.dspaudiences.v1+json (set automatically)

        Returns
            ApiResponse: ``200`` with DspAudienceEditResponse.
                - success (list[DspAudienceEditSuccessItem]): Successfully updated audiences.
                  Each: audienceId, idempotencyKey, index.
                - failed (list[DspAudienceEditErrorItem]): Failed updates.
                  Each: audienceId, idempotencyKey, index, httpStatusCode, message,
                  requestId, errors[].
            Error responses:
                ``400`` AdMutationException, ``401`` UnauthorizedException,
                ``403`` AccessDeniedException, ``404`` ResourceNotFoundException,
                ``429`` ThrottlingException, ``500`` InternalServerException,
                ``502`` BadGatewayException.
        """
        media_type = 'application/vnd.dspaudiences.v1+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), wrap=False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)