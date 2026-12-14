"""Creative management /sd/creatives.

Contract: Creative Management 3.0, the *Creative management* entry of Amazon DSP.
Five operations over five paths, all plain ``application/json``: no version.

**The paths are ``/sd/creatives``**, not ``/dsp/``: the contract reuses the
Sponsored Display resource, so a URL check here must look at the verb and the
path, not at the product name.

Only ``ClientId`` and ``Scope`` are declared. There is no account id header, and
``Scope`` is required.

207 on the create and the update; 200 on the two reads and the preview.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCreatives(Client):
    r"""Creative management - /sd/creatives

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative
    """

    @sp_endpoint('/sd/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives of the account. Read only.

        Query Params

        - ``startIndex``, ``count``, ``adGroupIdFilter``, ``creativeIdFilter``,
          ``moderationStatusFilter``. [optional]

        Keyword Args

        Returns
            ApiResponse, ``200``, with the creatives.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Creates creatives.

        Keyword Args

        Returns
            ApiResponse, **207** multi-status, one per creative.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Updates creatives in bulk.

        Keyword Args

        Returns
            ApiResponse, **207** multi-status.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives/preview', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def preview_creative(self, **kwargs) -> ApiResponse:
        r"""
        Renders a preview of a creative.

        Keyword Args

        Returns
            ApiResponse, ``200``, with the preview.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/moderation/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_moderation_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives with their moderation status. Read only.

        Query Params

        - ``language``: **required**. [required]
        - ``startIndex``, ``count``, ``adGroupIdFilter``, ``creativeIdFilter``. [optional]

        Keyword Args

        Returns
            ApiResponse, ``200``, with the moderation status.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)


class DspAdCreatives(Client):
    r"""DSP Native Ad Creative API v1 - /dsp/v1/adCreatives

    Contract: DSP Ad Creative API v1 (DSPAdCreativeAPI-V1_prod_3p.json)
    Nine operations across tags:
    - "DSP Ad Creative" (3): create, list, update
    - "DSP Ad Creative Moderation" (2): list moderations, list component moderations
    - "DSP Ad Creative Preview" (1): preview
    - "DSP Ad Creative Validation" (1): validate
    - "DSP Ad Experience" (2): update experiences, list experiences

    Requires ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``,
    and ``Amazon-Advertising-API-ClientId`` headers.
    Uses vendor media types per method (no class constant).
    """

    @sp_endpoint('/dsp/v1/adCreatives', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def create_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Creates a DSP native ad creative.

        Keyword Args
            body (dict): Creative resource payload (required). Fields:
                - name (str, required): Creative name, 1-255 chars
                - language (str, required): Creative language code
                - hostedType (str, required): HOSTED or EXTERNAL
                - adCreativeFormatProperties (dict, required): Format-specific properties
                - country (str): Country code
                - externalId (str): External tracking ID, 1-255 chars
                - adCreativeCategories (list): Category codes, max 20
                - adCreativeAttributes (list): Attribute codes, max 20
                - accessibilityText (str): Screen reader text
                - adChoicesPosition (str): TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT
                - additionalHtml (str): Supplemental HTML, max 5000 chars
                - autoLocalization (dict): Localization settings

        Returns
            ApiResponse, ``200``, with the created creative.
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def list_ad_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists DSP native ad creatives.

        Keyword Args
            body (dict): List request payload with filters (required). Fields:
                - adCreativeIdFilter (dict): ObjectIdFilter with ids (list) or exclude (bool)
                - maxResults (int): Page size, 1-100 (default: API max)
                - nextToken (str): Pagination token

        Returns
            ApiResponse, ``200``, with the creatives list.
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def update_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Updates a DSP native ad creative.

        Keyword Args
            adCreativeId (str): The creative ID (path parameter, required)
            body (dict): Creative resource payload (required). Fields (all optional):
                - name (str): Creative name, 1-255 chars
                - language (str): Creative language code
                - adCreativeFormatProperties (dict): Format-specific properties (update shape)
                - country (str): Country code
                - externalId (str): External tracking ID, 0-255 chars
                - adCreativeCategories (list): Category codes, max 20
                - adCreativeAttributes (list): Attribute codes, max 20
                - accessibilityText (str): Screen reader text
                - adChoicesPosition (str): TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT
                - additionalHtml (str): Supplemental HTML, max 5000 chars
                - autoLocalization (dict): Localization settings

        Returns
            ApiResponse, ``204`` No Content on success.
            Errors return ``application/json`` with error details.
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def list_ad_creative_moderation(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Retrieves moderation results for multiple ad creatives.

        Keyword Args
            version (str): the version in the request media type, ``1``. [optional]
            body (dict): Request payload (required). Fields:
                - adCreativeIdFilter (dict): ObjectIdFilter with ids (list) or exclude (bool)
                - maxResults (int): Page size, 1-100 (default: API max)
                - nextToken (str): Pagination token

        Returns
            ApiResponse, ``200``, with moderation statuses.
            Request media type: ``application/vnd.dspmoderation.v{version}+json``
            Response media type: ``application/vnd.dspadcreativemoderationresource+json``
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def list_component_moderation(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Retrieves moderation results of all components associated to a creative.

        Keyword Args
            version (str): the version in the request media type, ``1``. [optional]
            body (dict): Request payload (required). Fields:
                - adCreativeId (str, required): Creative ID
                - maxResults (int): Page size, 1-100 (default: API max)
                - nextToken (str): Pagination token

        Returns
            ApiResponse, ``200``, with component moderation details.
            Request media type: ``application/vnd.dspmoderation.v{version}+json``
            Response media type: ``application/vnd.dspadcreativecomponentmoderation+json``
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def preview_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Renders a preview of a DSP native ad creative.

        Keyword Args
            body (dict): Preview request payload (required). One of:
                - By creative ID: adCreativeId (str, required), adExperience (str, required)
                - By creative model: creative (dict, required), adExperience (str, required)
                Both accept optional: previewOverrides (dict) with filters for
                adChoicesPositionFilter, adCreativeFormatPreviewOverrides,
                languageFilter, previewLocationOverrides, previewSite

        Returns
            ApiResponse, ``200``, with preview content.
            Request media type: ``application/vnd.dspadcreativepreviewresource+json``
            Response media type: ``application/vnd.dspadCreative.v1+json``
        """
        request_media_type = 'application/vnd.dspadcreativepreviewresource+json'
        response_media_type = 'application/vnd.dspadCreative.v1+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/{}/validation', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def validate_ad_creative(self, **kwargs) -> ApiResponse:
        r"""
        Validates a DSP native ad creative for all ad experiences.

        Keyword Args
            adCreativeId (str): The creative ID (path parameter, required)
            nextToken (str): Pagination token. [optional]

        Returns
            ApiResponse, ``200``, with validation results per ad experience.
            Response media type: ``application/vnd.dspadexperiencevalidationresource+json``
            Response fields: totalResults, nextToken, validations[] with
            adExperience, validationStatus (VALID|INVALID), errors[]
        """
        path = fill_query_params(kwargs.pop('path'), kwargs.pop('adCreativeId'))
        response_media_type = 'application/vnd.dspadexperiencevalidationresource+json'
        headers = {
            'Accept': response_media_type
        }
        return self._request(path,
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adExperiences', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def update_ad_experiences(self, **kwargs) -> ApiResponse:
        r"""
        Updates ad experiences for a creative.

        Keyword Args
            body (dict): Request payload (required). Fields:
                - adCreativeId (str, required): Creative ID
                - adExperiences (list, required): Array of adExperience objects (min 1, max 10)
                  Each item: { "adExperience": "ASSET_BASED_CREATIVE" | "BRAND_STORE" | ... }
                  Valid values: ASSET_BASED_CREATIVE, BRAND_STORE, IMAGE, IMAGE_MOBILE_AAP,
                  IMAGE_MOBILE_OO, LEGACY_THIRD_PARTY_DESKTOP, LEGACY_THIRD_PARTY_MOBILE_AAP,
                  LEGACY_THIRD_PARTY_MOBILE_OO, LEGACY_THIRD_PARTY_VIDEO, LEGACY_VIDEO,
                  ONLINE_VIDEO, RESPONSIVE_ECOMMERCE, STANDARD_AUDIO, STANDARD_DISPLAY,
                  STREAMING_TV_VIDEO, THIRD_PARTY_AUDIO, THIRD_PARTY_DISPLAY, THIRD_PARTY_VIDEO

        Returns
            ApiResponse, ``204`` No Content on success.
            Errors return ``application/json`` with error details.
            Request media type: ``application/vnd.dspadexperienceresource+json``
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
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId', 'Amazon-Advertising-API-ClientId'])
    def list_ad_experiences(self, **kwargs) -> ApiResponse:
        r"""
        Lists ad experiences for creatives.

        Keyword Args
            body (dict): List request payload (required). Fields:
                - adCreativeIdFilter (dict): ObjectIdFilter with include (list of IDs, max 100)
                - maxResults (int): Page size, 1-100 (default: API max)
                - nextToken (str): Pagination token

        Returns
            ApiResponse, ``200``, with ad experiences list.
            Request media type: ``application/vnd.dspadExperience.v1+json``
            Response media type: ``application/vnd.dspadexperienceresource+json``
            Response fields: totalResults, nextToken, adCreatives[] with adCreativeId and adExperiences[]
        """
        request_media_type = 'application/vnd.dspadExperience.v1+json'
        response_media_type = 'application/vnd.dspadexperienceresource+json'
        headers = {
            'Accept': response_media_type,
            'Content-Type': request_media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)