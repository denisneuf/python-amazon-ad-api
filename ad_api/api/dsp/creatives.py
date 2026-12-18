"""Creative management - Sponsored Display (/sd/creatives) and DSP Native Ad Creative (/dsp/v1/adCreatives).

Two contract specs:
- CreativeManagement_prod_3p.json: Sponsored Display creatives at /sd/creatives (5 operations, plain application/json).
- DSPAdCreativeAPI-V1_prod_3p.json: DSP native ad creatives at /dsp/v1/adCreatives (9 operations, vendor media types).

Only Amazon-Advertising-API-Scope and Amazon-Ads-AccountId headers are used per spec;
Amazon-Advertising-API-ClientId is added automatically by the base client.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCreatives(Client):
    r"""Sponsored Display Creative Management - /sd/creatives

    Contract: Creative Management 3.0 (CreativeManagement_prod_3p.json)
    Five operations: list, create, update, preview, list moderations.
    All requests and responses use plain ``application/json``.
    Requires ``Amazon-Advertising-API-Scope`` header; no account ID header.
    """

    @sp_endpoint('/sd/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored Display creatives.

        Operation ID: ``listCreatives``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **startIndex**
             - int
             - No
             - 0-indexed record offset for pagination. Default: 0.
           * - **count**
             - int
             - No
             - Number of creatives per page. Default: API max page size.
           * - **adGroupIdFilter**
             - str
             - No
             - Comma-delimited ad group IDs (AND chained with other filters).
           * - **creativeIdFilter**
             - str
             - No
             - Comma-delimited creative IDs (mutually exclusive with adGroupIdFilter).
           * - **moderationStatusFilter**
             - str
             - No
             - Filter by moderation status.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.

        Returns

        ApiResponse: ``200`` with array of Creative objects.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **creativeId**
             - int
             - Creative identifier.
           * - **adGroupId**
             - int
             - Ad group identifier.
           * - **creativeType**
             - str
             - Creative type (IMAGE or VIDEO).
           * - **properties**
             - object
             - Creative properties object.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored Display creatives (batch up to 100).

        Operation ID: ``createCreatives``

        Request Body [Required]
            Media type: ``application/json``

            Array of CreateCreative objects (min 1, max 100).

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupId**
                 - int
                 - **Yes**
                 - Ad group identifier.
               * - **creativeType**
                 - str
                 - **Yes**
                 - "IMAGE" or "VIDEO".
               * - **properties**
                 - object
                 - **Yes**
                 - CreativeProperties object. Mutable fields: brandLogo, headline,
                   squareImages, horizontalImages, verticalImages, squareCustomImage,
                   rectCustomImage, video, callToActions, hasTermsAndConditions.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``207`` Multi-Status with array of CreativeResponse objects.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **creativeId**
             - int
             - Created creative identifier.
           * - **code**
             - str
             - Response code.
           * - **details**
             - str
             - Response details.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored Display creatives in batch.

        Operation ID: ``updateCreatives``

        Request Body [Required]
            Media type: ``application/json``

            Array of CreativeUpdate objects.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **creativeId**
                 - int
                 - **Yes**
                 - Creative identifier (readOnly).
               * - **properties**
                 - object
                 - **Yes**
                 - CreativeProperties object. Only mutable fields accepted:
                   brandLogo, headline. Other property fields are ignored.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``207`` Multi-Status with array of CreativeResponse objects.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **creativeId**
             - int
             - Creative identifier.
           * - **code**
             - str
             - Response code.
           * - **details**
             - str
             - Response details.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives/preview', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def preview_creative(self, **kwargs) -> ApiResponse:
        r"""
        Renders a preview of a Sponsored Display creative.

        Operation ID: ``postCreativePreview``

        Request Body [Required]
            Media type: ``application/json``

            CreativePreviewRequest object.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **creative**
                 - object
                 - **Yes**
                 - Full creative model (Creative object).
               * - **previewConfiguration**
                 - object
                 - **Yes**
                 - Preview settings (CreativePreviewConfiguration object).

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with CreativePreviewResponse.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **previewHtml**
             - str
             - Rendered preview HTML.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/moderation/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_moderation_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists creative moderation statuses for Sponsored Display creatives.

        Operation ID: ``listCreativeModerations``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **language**
             - str
             - **Yes**
             - Locale code for returned moderation metadata.
           * - **startIndex**
             - int
             - No
             - Pagination offset. Default: 0.
           * - **count**
             - int
             - No
             - Page size. Default: 5000, max: 5000.
           * - **adGroupIdFilter**
             - str
             - No
             - Comma-delimited ad group IDs (mutually exclusive with creativeIdFilter).
           * - **creativeIdFilter**
             - str
             - No
             - Comma-delimited creative IDs (mutually exclusive with adGroupIdFilter).

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.

        Returns

        ApiResponse: ``200`` with array of CreativeModeration objects.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **creativeId**
             - int
             - Creative identifier.
           * - **adGroupId**
             - int
             - Ad group identifier.
           * - **moderationStatus**
             - str
             - Moderation status.
           * - **moderationDetails**
             - list
             - Moderation detail objects.
           * - **locale**
             - str
             - Locale code.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)


class DspAdCreatives(Client):
    r"""DSP Native Ad Creative API v1 - /dsp/v1/adCreatives and /dsp/v1/adExperiences

    Contract: DSP Ad Creative API v1 (DSPAdCreativeAPI-V1_prod_3p.json)
    Nine operations across five functional tags:
    - "DSP Ad Creative" (3): createAdCreativeV1, listAdCreativesV1, updateAdCreativeV1
    - "DSP Ad Creative Moderation" (2): listAdCreativeModerationV1, DspPostAdCreativeComponentModerationV1
    - "DSP Ad Creative Preview" (1): previewAdCreativeV1
    - "DSP Ad Creative Validation" (1): validateAdCreativeV1
    - "DSP Ad Experience" (2): updateAdExperiencesV1, listAdExperiencesV1

    Requires headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``.
    ``Amazon-Advertising-API-ClientId`` is added automatically by the base client.
    Each endpoint uses its own vendor media type (no class constant).
    Request and response media types may differ; handled per method.
    """

    @sp_endpoint('/dsp/v1/adCreatives', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Creates a DSP native ad creative.

        Operation ID: ``createAdCreativeV1``

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeresource+json``

            DspCreateAdCreativeRequestContent object.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - **Yes**
                 - Creative name, 1-255 chars.
               * - **language**
                 - str
                 - **Yes**
                 - Creative language code (e.g., "en_US").
               * - **hostedType**
                 - str
                 - **Yes**
                 - "HOSTED" or "EXTERNAL".
               * - **adCreativeFormatProperties**
                 - dict
                 - **Yes**
                 - Format-specific properties object. Structure varies by adCreativeFormatType
                   (AUDIO, DISPLAY, VIDEO, etc.).
               * - **country**
                 - str
                 - No
                 - Country code (ISO 3166-1 alpha-2).
               * - **externalId**
                 - str
                 - No
                 - External tracking ID, 1-255 chars.
               * - **adCreativeCategories**
                 - list
                 - No
                 - Category codes, max 20 items.
               * - **adCreativeAttributes**
                 - list
                 - No
                 - Attribute codes, max 20 items.
               * - **accessibilityText**
                 - str
                 - No
                 - Screen reader accessible name.
               * - **adChoicesPosition**
                 - str
                 - No
                 - "TOP_LEFT", "TOP_RIGHT", "BOTTOM_LEFT", "BOTTOM_RIGHT".
               * - **additionalHtml**
                 - str
                 - No
                 - Supplemental HTML for surveys, max 5000 chars.
               * - **autoLocalization**
                 - dict
                 - No
                 - Localization settings object.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadcreativeresource+json (set automatically)
        - **Accept**: application/vnd.dspadcreativeresource+json (set automatically)

        Returns

        ApiResponse: ``200`` with createAdCreativeV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **adCreativeId**
             - str
             - The created creative ID.

        Error responses (application/json):
        ``400`` DspBadRequestException, ``401`` DspUnauthorizedException,
        ``403`` DspForbiddenException, ``404`` DspNotFoundException,
        ``409`` DspConflictException, ``415`` DspUnsupportedMediaTypeException,
        ``429`` DspTooManyRequestsException, ``500`` DspInternalServerException.
        """
        media_type = 'application/vnd.dspadcreativeresource+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists DSP native ad creatives with filtering and pagination.

        Operation ID: ``listAdCreativesV1``

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeresource+json``

            DspListAdCreativeRequestContent object.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeIdFilter**
                 - object
                 - No
                 - ObjectIdFilter with: ids (list[str]), exclude (bool).
               * - **maxResults**
                 - int
                 - No
                 - Page size, 1-100. Default: API max.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadcreativeresource+json (set automatically)
        - **Accept**: application/vnd.dspadcreativeresource+json (set automatically)

        Returns

        ApiResponse: ``200`` with listAdCreativesV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **adCreatives**
             - list
             - Array of DspAdCreativeListObject summaries.
           * - **adCreatives[].adCreativeId**
             - str
             - Creative identifier.
           * - **adCreatives[].name**
             - str
             - Creative name.
           * - **adCreatives[].adCreativeFormatType**
             - str
             - Format type (AUDIO, DISPLAY, VIDEO, etc.).
           * - **adCreatives[].adCreativeFormatProperties**
             - dict
             - Format-specific properties.
           * - **adCreatives[].hostedType**
             - str
             - "HOSTED" or "EXTERNAL".
           * - **adCreatives[].language**
             - str
             - Language code.
           * - **adCreatives[].country**
             - str
             - Country code.
           * - **adCreatives[].externalId**
             - str
             - External tracking ID.
           * - **adCreatives[].adCreativeCategories**
             - list
             - Category codes.
           * - **adCreatives[].adCreativeAttributes**
             - list
             - Attribute codes.
           * - **adCreatives[].creationTime**
             - str
             - ISO timestamp of creation.
           * - **adCreatives[].lastUpdateTime**
             - str
             - ISO timestamp of last update.
           * - **nextToken**
             - str
             - Token for next page.
           * - **totalResults**
             - int
             - Total matching creatives.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        media_type = 'application/vnd.dspadcreativeresource+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/{}', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Updates a DSP native ad creative (partial update).

        Operation ID: ``updateAdCreativeV1``

        Path Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **adCreativeId**
             - str
             - **Yes**
             - The creative ID (path parameter).

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeresource+json``

            DspUpdateAdCreativeRequestContent object (all fields optional).

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - No
                 - Creative name, 1-255 chars.
               * - **language**
                 - str
                 - No
                 - Creative language code.
               * - **adCreativeFormatProperties**
                 - dict
                 - No
                 - Format-specific properties (update shape).
               * - **country**
                 - str
                 - No
                 - Country code.
               * - **externalId**
                 - str
                 - No
                 - External tracking ID, 0-255 chars.
               * - **adCreativeCategories**
                 - list
                 - No
                 - Category codes, max 20.
               * - **adCreativeAttributes**
                 - list
                 - No
                 - Attribute codes, max 20.
               * - **accessibilityText**
                 - str
                 - No
                 - Screen reader text.
               * - **adChoicesPosition**
                 - str
                 - No
                 - "TOP_LEFT", "TOP_RIGHT", "BOTTOM_LEFT", "BOTTOM_RIGHT".
               * - **additionalHtml**
                 - str
                 - No
                 - Supplemental HTML, max 5000 chars.
               * - **autoLocalization**
                 - dict
                 - No
                 - Localization settings.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadcreativeresource+json (set automatically)
        - **Accept**: application/json (set automatically - response is 204 No Content or JSON error)

        Returns

        ApiResponse: ``204`` No Content on success.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        request_media_type = 'application/vnd.dspadcreativeresource+json'
        path = fill_query_params(kwargs.pop('path'), kwargs.pop('adCreativeId'))
        headers = {
            'Accept': 'application/json',
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path,
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/moderations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_creative_moderation(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Retrieves moderation results for multiple ad creatives.

        Operation ID: ``listAdCreativeModerationV1``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **version**
             - str
             - No
             - Request media type version. Default: "1".

        Request Body [Required]
            Media type: ``application/vnd.dspmoderation.v{version}+json``

            DspListAdCreativeModerationRequestContent object.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeIdFilter**
                 - object
                 - No
                 - ObjectIdFilter with: ids (list[str]), exclude (bool).
               * - **maxResults**
                 - int
                 - No
                 - Page size, 1-100. Default: API max.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspmoderation.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspadcreativemoderationresource+json (set automatically)

        Returns

        ApiResponse: ``200`` with listAdCreativeModerationV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **adCreativeStatuses**
             - list
             - Array of DspAdCreativeModerationStatusListItem per creative.
           * - **adCreativeStatuses[].adCreativeId**
             - str
             - Creative identifier.
           * - **adCreativeStatuses[].adExperienceStatuses**
             - list
             - Per ad experience status array.
           * - **adCreativeStatuses[].adExperienceStatuses[].adExperience**
             - str
             - Ad experience enum value.
           * - **adCreativeStatuses[].adExperienceStatuses[].moderationStatus**
             - str
             - Moderation status (APPROVED, REJECTED, PENDING, etc.).
           * - **adCreativeStatuses[].adExperienceStatuses[].moderationDetails**
             - list
             - Moderation detail objects.
           * - **nextToken**
             - str
             - Pagination token.
           * - **totalResults**
             - int
             - Total matching creatives.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        request_media_type = 'application/vnd.dspmoderation.v' + version + '+json'
        response_media_type = 'application/vnd.dspadcreativemoderationresource+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/componentModerations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_component_moderation(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Retrieves moderation results of all components associated to a creative.

        Operation ID: ``DspPostAdCreativeComponentModerationV1``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **version**
             - str
             - No
             - Request media type version. Default: "1".

        Request Body [Required]
            Media type: ``application/vnd.dspmoderation.v{version}+json``

            DspAdCreativeComponentModerationRequestPayload object.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeId**
                 - str
                 - **Yes**
                 - Creative ID.
               * - **maxResults**
                 - int
                 - No
                 - Page size, 1-100. Default: API max.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspmoderation.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspadcreativecomponentmoderation+json (set automatically)

        Returns

        ApiResponse: ``200`` with DspPostAdCreativeComponentModerationV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **adCreativeId**
             - str
             - The creative ID.
           * - **componentModerations**
             - list
             - Per-component moderation details.
           * - **componentModerations[].componentType**
             - str
             - Component type.
           * - **componentModerations[].moderationStatus**
             - str
             - Moderation status.
           * - **componentModerations[].moderationDetails**
             - list
             - Moderation detail objects.
           * - **nextToken**
             - str
             - Pagination token.
           * - **totalResults**
             - int
             - Total components.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.

        Note
            Component moderation is only done for ad experiences:
            STANDARD_DISPLAY and ASSET_BASED_CREATIVE.
        """
        request_media_type = 'application/vnd.dspmoderation.v' + version + '+json'
        response_media_type = 'application/vnd.dspadcreativecomponentmoderation+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/preview', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def preview_ad_creative(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Renders a preview of a DSP native ad creative for a specific ad experience.

        Operation ID: ``previewAdCreativeV1``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **version**
             - str
             - No
             - Response media type version. Default: "1".

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativepreviewresource+json``

            DspPreviewAdCreativeRequestContent (oneOf two shapes).

            **Shape 1: By creative ID**

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeId**
                 - str
                 - **Yes**
                 - Existing creative ID.
               * - **adExperience**
                 - str
                 - **Yes**
                 - Ad experience enum value.
               * - **previewOverrides**
                 - dict
                 - No
                 - DspAdCreativePreviewFilters.

            **Shape 2: By creative model**

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **creative**
                 - dict
                 - **Yes**
                 - Full DspCreateAdCreativeRequestContent object.
               * - **adExperience**
                 - str
                 - **Yes**
                 - Ad experience enum value.
               * - **previewOverrides**
                 - dict
                 - No
                 - DspAdCreativePreviewFilters.

        Ad experience values: ASSET_BASED_CREATIVE, BRAND_STORE, IMAGE,
        IMAGE_MOBILE_AAP, IMAGE_MOBILE_OO, LEGACY_THIRD_PARTY_DESKTOP,
        LEGACY_THIRD_PARTY_MOBILE_AAP, LEGACY_THIRD_PARTY_MOBILE_OO,
        LEGACY_THIRD_PARTY_VIDEO, LEGACY_VIDEO, ONLINE_VIDEO,
        RESPONSIVE_ECOMMERCE, STANDARD_AUDIO, STANDARD_DISPLAY,
        STREAMING_TV_VIDEO, THIRD_PARTY_AUDIO, THIRD_PARTY_DISPLAY,
        THIRD_PARTY_VIDEO.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadcreativepreviewresource+json (set automatically)
        - **Accept**: application/vnd.dspadCreative.v{version}+json (set automatically)

        Returns

        ApiResponse: ``200`` with previewAdCreativeV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **previewContent**
             - str
             - Rendered preview HTML/content.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        request_media_type = 'application/vnd.dspadcreativepreviewresource+json'
        response_media_type = 'application/vnd.dspadCreative.v' + version + '+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/{}/validation', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def validate_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Validates a DSP native ad creative for all ad experiences.

        Operation ID: ``validateAdCreativeV1``

        Path Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **adCreativeId**
             - str
             - **Yes**
             - The creative ID (path parameter).

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **nextToken**
             - str
             - No
             - Pagination token for validation results.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Accept**: application/vnd.dspadexperiencevalidationresource+json (set automatically)

        Returns

        ApiResponse: ``200`` with validateAdCreativeV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **validations**
             - list
             - Array of DspAdExperienceValidationListItem per ad experience.
           * - **validations[].adExperience**
             - str
             - Ad experience enum value.
           * - **validations[].validationStatus**
             - str
             - VALID or INVALID.
           * - **validations[].errors**
             - list
             - Error objects with errorCode, errorMessage, errorDetails.
           * - **nextToken**
             - str
             - Pagination token.
           * - **totalResults**
             - int
             - Total ad experiences validated.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        path = fill_query_params(kwargs.pop('path'), kwargs.pop('adCreativeId'))
        response_media_type = 'application/vnd.dspadexperiencevalidationresource+json'
        headers = {
            'Accept': response_media_type
        }
        return self._request(path,
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adExperiences', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_ad_experiences(self, **kwargs) -> ApiResponse:
        r"""
        Updates ad experiences associated with a creative.

        Operation ID: ``updateAdExperiencesV1``

        Request Body [Required]
            Media type: ``application/vnd.dspadexperienceresource+json``

            Object with:

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeId**
                 - str
                 - **Yes**
                 - Creative ID.
               * - **adExperiences**
                 - list[str]
                 - **Yes**
                 - Array of ad experience enum values. Min 1, max 10 items.

        Valid ad experience values:
        ASSET_BASED_CREATIVE, BRAND_STORE, IMAGE, IMAGE_MOBILE_AAP,
        IMAGE_MOBILE_OO, LEGACY_THIRD_PARTY_DESKTOP, LEGACY_THIRD_PARTY_MOBILE_AAP,
        LEGACY_THIRD_PARTY_MOBILE_OO, LEGACY_THIRD_PARTY_VIDEO, LEGACY_VIDEO,
        ONLINE_VIDEO, RESPONSIVE_ECOMMERCE, STANDARD_AUDIO, STANDARD_DISPLAY,
        STREAMING_TV_VIDEO, THIRD_PARTY_AUDIO, THIRD_PARTY_DISPLAY, THIRD_PARTY_VIDEO.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadexperienceresource+json (set automatically)
        - **Accept**: application/json (set automatically - response is 204 No Content or JSON error)

        Returns

        ApiResponse: ``204`` No Content on success.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        request_media_type = 'application/vnd.dspadexperienceresource+json'
        headers = {
            'Accept': 'application/json',
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adExperiences/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_experiences(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists ad experiences for creatives with filtering and pagination.

        Operation ID: ``listAdExperiencesV1``

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 15 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **version**
             - str
             - No
             - Request media type version. Default: "1".

        Request Body [Required]
            Media type: ``application/vnd.dspadExperience.v{version}+json``

            Object with:

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adCreativeIdFilter**
                 - object
                 - No
                 - ObjectIdFilter with: include (list[str], max 100).
               * - **maxResults**
                 - int
                 - No
                 - Page size, 1-100. Default: API max.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): DSP Advertiser ID.
        - **Content-Type**: application/vnd.dspadExperience.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspadexperienceresource+json (set automatically)

        Returns

        ApiResponse: ``200`` with listAdExperiencesV1ResponseContent.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **adCreatives**
             - list
             - Array of DspAdCreativeExperienceListItem per creative.
           * - **adCreatives[].adCreativeId**
             - str
             - Creative identifier.
           * - **adCreatives[].adExperiences**
             - list[str]
             - Array of ad experience enum values.
           * - **nextToken**
             - str
             - Pagination token.
           * - **totalResults**
             - int
             - Total creatives.

        Error responses (application/json):
        ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500``.
        """
        request_media_type = 'application/vnd.dspadExperience.v' + version + '+json'
        response_media_type = 'application/vnd.dspadexperienceresource+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)