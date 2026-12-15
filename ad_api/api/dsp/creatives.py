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
            startIndex (int): 0-indexed record offset for pagination. Default: 0.
            count (int): Number of creatives per page. Default: API max page size.
            adGroupIdFilter (str): Comma-delimited ad group IDs (AND chained with other filters).
            creativeIdFilter (str): Comma-delimited creative IDs (mutually exclusive with adGroupIdFilter).
            moderationStatusFilter (str): Filter by moderation status.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.

        Returns

        ApiResponse: ``200`` with array of Creative objects.

        Creative fields: creativeId, adGroupId, creativeType (IMAGE|VIDEO), properties.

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

        Request Body (application/json, required)
            Array of CreateCreative objects (min 1, max 100). Each requires:
            - adGroupId (int, required): Ad group identifier.
            - creativeType (str, required): "IMAGE" or "VIDEO".
            - properties (CreativeProperties, required): Creative properties object.
            Mutable fields: brandLogo, headline, squareImages, horizontalImages,
            verticalImages, squareCustomImage, rectCustomImage, video, callToActions, hasTermsAndConditions.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``207`` Multi-Status with array of CreativeResponse objects.

        Each: creativeId (int), code (str), details (str).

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

        Request Body (application/json, required)
            Array of CreativeUpdate objects. Each requires:
            - creativeId (int, required, readOnly): Creative identifier.
            - properties (CreativeProperties, required): Only mutable fields accepted:
            brandLogo, headline. Other property fields are ignored.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``207`` Multi-Status with array of CreativeResponse objects.

        Each: creativeId (int), code (str), details (str).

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

        Request Body (application/json, required)
            CreativePreviewRequest object with:
            - creative (Creative, required): Full creative model.
            - previewConfiguration (CreativePreviewConfiguration, required): Preview settings.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with CreativePreviewResponse.

        Field: previewHtml (str) - rendered preview HTML.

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
            language (str, required): Locale code for returned moderation metadata.
            startIndex (int): Pagination offset. Default: 0.
            count (int): Page size. Default: 5000, max: 5000.
            adGroupIdFilter (str): Comma-delimited ad group IDs (mutually exclusive with creativeIdFilter).
            creativeIdFilter (str): Comma-delimited creative IDs (mutually exclusive with adGroupIdFilter).

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.

        Returns
            ApiResponse: ``200`` with array of CreativeModeration objects.

        Fields: creativeId, adGroupId, moderationStatus, moderationDetails, locale.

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

        Request Body (application/vnd.dspadcreativeresource+json, required)
            DspCreateAdCreativeRequestContent object with:

            name
                (str, required): Creative name, 1-255 chars.
            language
                (str, required): Creative language code (e.g., "en_US").
            hostedType
                (str, required): "HOSTED" or "EXTERNAL".
            adCreativeFormatProperties
                (dict, required): Format-specific properties object.
                Structure varies by adCreativeFormatType (AUDIO, DISPLAY, VIDEO, etc.).
            country
                (str): Country code (ISO 3166-1 alpha-2).
            externalId
                (str): External tracking ID, 1-255 chars.
            adCreativeCategories
                (list): Category codes, max 20 items.
            adCreativeAttributes
                (list): Attribute codes, max 20 items.
            accessibilityText
                (str): Screen reader accessible name.
            adChoicesPosition
                (str): "TOP_LEFT", "TOP_RIGHT", "BOTTOM_LEFT", "BOTTOM_RIGHT".
            additionalHtml
                (str): Supplemental HTML for surveys, max 5000 chars.
            autoLocalization
                (dict): Localization settings object.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadcreativeresource+json (set automatically)
            Accept: application/vnd.dspadcreativeresource+json (set automatically)

        Returns
            ApiResponse: ``200`` with createAdCreativeV1ResponseContent.
                Field: adCreativeId (str) - the created creative ID.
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

        Request Body (application/vnd.dspadcreativeresource+json, required)
            DspListAdCreativeRequestContent object with:
            - adCreativeIdFilter (dict): ObjectIdFilter with:
                - ids (list[str]): Creative IDs to include.
                - exclude (bool): Whether to exclude the listed IDs.
            - maxResults (int): Page size, 1-100. Default: API max.
            - nextToken (str): Pagination token from previous response.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadcreativeresource+json (set automatically)
            Accept: application/vnd.dspadcreativeresource+json (set automatically)

        Returns
            ApiResponse: ``200`` with listAdCreativesV1ResponseContent.
                Fields:
                - adCreatives (list[DspAdCreativeListObject]): Creative summaries.
                  Each: adCreativeId, name, adCreativeFormatType, adCreativeFormatProperties,
                  hostedType, language, country, externalId, adCreativeCategories,
                  adCreativeAttributes, creationTime, lastUpdateTime.
                - nextToken (str): Token for next page.
                - totalResults (int): Total matching creatives.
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
            adCreativeId (str, required): The creative ID.

        Request Body (application/vnd.dspadcreativeresource+json, required)
            DspUpdateAdCreativeRequestContent object (all fields optional):

            name
                (str): Creative name, 1-255 chars.
            language
                (str): Creative language code.
            adCreativeFormatProperties
                (dict): Format-specific properties (update shape).
            country
                (str): Country code.
            externalId
                (str): External tracking ID, 0-255 chars.
            adCreativeCategories
                (list): Category codes, max 20.
            adCreativeAttributes
                (list): Attribute codes, max 20.
            accessibilityText
                (str): Screen reader text.
            adChoicesPosition
                (str): "TOP_LEFT", "TOP_RIGHT", "BOTTOM_LEFT", "BOTTOM_RIGHT".
            additionalHtml
                (str): Supplemental HTML, max 5000 chars.
            autoLocalization
                (dict): Localization settings.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadcreativeresource+json (set automatically)
            Accept: application/json (set automatically - response is 204 No Content or JSON error)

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
            version (str): Request media type version. Default: "1".

        Request Body (application/vnd.dspmoderation.v{version}+json, required)
            DspListAdCreativeModerationRequestContent object with:
            - adCreativeIdFilter (dict): ObjectIdFilter with:
                - ids (list[str]): Creative IDs to include.
                - exclude (bool): Whether to exclude the listed IDs.
            - maxResults (int): Page size, 1-100. Default: API max.
            - nextToken (str): Pagination token.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspmoderation.v{version}+json (set automatically)
            Accept: application/vnd.dspadcreativemoderationresource+json (set automatically)

        Returns
            ApiResponse: ``200`` with listAdCreativeModerationV1ResponseContent.
                Fields:
                - adCreativeStatuses (list[DspAdCreativeModerationStatusListItem]): Status per creative.
                  Each: adCreativeId, adExperienceStatuses[] with adExperience,
                  moderationStatus (APPROVED|REJECTED|PENDING|...), moderationDetails[].
                - nextToken (str): Pagination token.
                - totalResults (int): Total matching creatives.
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
            version (str): Request media type version. Default: "1".

        Request Body (application/vnd.dspmoderation.v{version}+json, required)
            DspAdCreativeComponentModerationRequestPayload object with:
            - adCreativeId (str, required): Creative ID.
            - maxResults (int): Page size, 1-100. Default: API max.
            - nextToken (str): Pagination token.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspmoderation.v{version}+json (set automatically)
            Accept: application/vnd.dspadcreativecomponentmoderation+json (set automatically)

        Returns
            ApiResponse: ``200`` with DspPostAdCreativeComponentModerationV1ResponseContent.
                Fields:
                - adCreativeId (str): The creative ID.
                - componentModerations (list): Per-component moderation details.
                  Each: componentType, moderationStatus, moderationDetails[].
                - nextToken (str): Pagination token.
                - totalResults (int): Total components.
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
            version (str): Response media type version. Default: "1".

        Request Body (application/vnd.dspadcreativepreviewresource+json, required)
            DspPreviewAdCreativeRequestContent (oneOf two shapes):
            1. By creative ID:
               - adCreativeId (str, required): Existing creative ID.
               - adExperience (str, required): Ad experience enum value.
               - previewOverrides (dict, optional): DspAdCreativePreviewFilters.
            2. By creative model:
               - creative (dict, required): Full DspCreateAdCreativeRequestContent object.
               - adExperience (str, required): Ad experience enum value.
               - previewOverrides (dict, optional): DspAdCreativePreviewFilters.

            Ad experience values: ASSET_BASED_CREATIVE, BRAND_STORE, IMAGE,
            IMAGE_MOBILE_AAP, IMAGE_MOBILE_OO, LEGACY_THIRD_PARTY_DESKTOP,
            LEGACY_THIRD_PARTY_MOBILE_AAP, LEGACY_THIRD_PARTY_MOBILE_OO,
            LEGACY_THIRD_PARTY_VIDEO, LEGACY_VIDEO, ONLINE_VIDEO,
            RESPONSIVE_ECOMMERCE, STANDARD_AUDIO, STANDARD_DISPLAY,
            STREAMING_TV_VIDEO, THIRD_PARTY_AUDIO, THIRD_PARTY_DISPLAY,
            THIRD_PARTY_VIDEO.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadcreativepreviewresource+json (set automatically)
            Accept: application/vnd.dspadCreative.v{version}+json (set automatically)

        Returns
            ApiResponse: ``200`` with previewAdCreativeV1ResponseContent.
                Field: previewContent (str) - rendered preview HTML/content.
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
            adCreativeId (str, required): The creative ID.

        Query Parameters
            nextToken (str): Pagination token for validation results.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Accept: application/vnd.dspadexperiencevalidationresource+json (set automatically)

        Returns
            ApiResponse: ``200`` with validateAdCreativeV1ResponseContent.
                Fields:
                - validations (list[DspAdExperienceValidationListItem]): Per ad experience.
                  Each: adExperience (str), validationStatus (VALID|INVALID),
                  errors[] with errorCode, errorMessage, errorDetails.
                - nextToken (str): Pagination token.
                - totalResults (int): Total ad experiences validated.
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

        Request Body (application/vnd.dspadexperienceresource+json, required)
            Object with:
            - adCreativeId (str, required): Creative ID.
            - adExperiences (list[str], required): Array of ad experience enum values.
              Min 1, max 10 items. Valid values:
              ASSET_BASED_CREATIVE, BRAND_STORE, IMAGE, IMAGE_MOBILE_AAP,
              IMAGE_MOBILE_OO, LEGACY_THIRD_PARTY_DESKTOP, LEGACY_THIRD_PARTY_MOBILE_AAP,
              LEGACY_THIRD_PARTY_MOBILE_OO, LEGACY_THIRD_PARTY_VIDEO, LEGACY_VIDEO,
              ONLINE_VIDEO, RESPONSIVE_ECOMMERCE, STANDARD_AUDIO, STANDARD_DISPLAY,
              STREAMING_TV_VIDEO, THIRD_PARTY_AUDIO, THIRD_PARTY_DISPLAY, THIRD_PARTY_VIDEO.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadexperienceresource+json (set automatically)
            Accept: application/json (set automatically - response is 204 No Content or JSON error)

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
            version (str): Request media type version. Default: "1".

        Request Body (application/vnd.dspadExperience.v{version}+json, required)
            Object with:
            - adCreativeIdFilter (dict): ObjectIdFilter with:
                - include (list[str]): Creative IDs to include (max 100).
            - maxResults (int): Page size, 1-100. Default: API max.
            - nextToken (str): Pagination token.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): DSP Advertiser ID.
            Content-Type: application/vnd.dspadExperience.v{version}+json (set automatically)
            Accept: application/vnd.dspadexperienceresource+json (set automatically)

        Returns
            ApiResponse: ``200`` with listAdExperiencesV1ResponseContent.
                Fields:
                - adCreatives (list[DspAdCreativeExperienceListItem]): Per creative.
                  Each: adCreativeId (str), adExperiences (list[str]).
                - nextToken (str): Pagination token.
                - totalResults (int): Total creatives.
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