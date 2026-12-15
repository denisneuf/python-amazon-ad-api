"""Combined audiences /dsp/audiences/combinedAudiences.

Contract: Combined Audience API 3.0 (CombinedAudienceAPI_prod_3p.json)
Two operations:
- CreateCombinedAudience (POST /dsp/audiences/combinedAudiences)
- GetCombinedAudienceDetails (GET /dsp/audiences/combinedAudiences/{audienceId})

Each operation uses its own vendor media type family:
- Create request: ``application/vnd.createcombinedaudiencerequestbody.v1+json``
- Create response: ``application/vnd.createcombinedaudienceresponse.v1+json`` (200)
- Get response: ``application/vnd.getcombinedaudiencedetailsresponse.v1+json`` (200)

Required headers: ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope``
Query param: ``advertiserId`` (required for both)
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCombinedAudiences(Client):
    r"""Combined audiences - /dsp/audiences/combinedAudiences

    Contract: Combined Audience API 3.0 (CombinedAudienceAPI_prod_3p.json)
    Two operations under tag "Combined audiences":
    - ``CreateCombinedAudience``: POST /dsp/audiences/combinedAudiences
    - ``GetCombinedAudienceDetails``: GET /dsp/audiences/combinedAudiences/{audienceId}

    Each operation uses distinct vendor media types (no shared type between request/response).
    Requires ``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope`` headers.
    ``advertiserId`` query parameter required for both operations.
    """

    @sp_endpoint('/dsp/audiences/combinedAudiences', method='POST',
                 headers=['Amazon-Advertising-API-ClientId', 'Amazon-Advertising-API-Scope'])
    def create_combined_audience(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a new combined audience from an audience expression.

        Operation ID: ``CreateCombinedAudience``

        Query Parameters
            advertiserId (str, required): The DSP advertiser ID (Rodeo Entity ID).

        Request Body (application/vnd.createcombinedaudiencerequestbody.v1+json, required)

        CreateCombinedAudienceRequestBody:

        name
            (str, required): Combined audience name, 1-128 chars.
        description
            (str, required): Combined audience description, 1-1000 chars.
        idempotencyKey
            (str, required): Unique UUID (format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx).
        inputExpression
            (Expression, required): The audience targeting expression.

            audienceTargetingExpression
                (AudienceTargetingExpression, required):

                audiences
                    (list[AudienceV1], required, min 1, max 100):

                    audienceId
                        (str, required): Audience ID from audiences/list.
                    groupId
                        (str, required): Customer-provided group identifier (not stored).
                    negative
                        (bool, required): true = exclude, false = include. Only one state per groupId.

                Up to 10 include groups, 1 exclude group. Up to 100 audienceIds per group.

        Headers
            Amazon-Advertising-API-ClientId (str, required): Client identifier.
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Content-Type: application/vnd.createcombinedaudiencerequestbody.v1+json (set automatically)
            Accept: application/vnd.createcombinedaudienceresponse.v1+json (set automatically)

        Returns
            ApiResponse: ``200`` with CreateCombinedAudienceResponseContent.
                - audienceId (str): Created combined audience identifier.
            Error responses:
                ``400`` DspBadRequestExceptionV1ResponseContent
                ``401`` DspUnauthorizedExceptionV1ResponseContent
                ``403`` DspForbiddenExceptionV1ResponseContent
                ``404`` DspNotFoundExceptionV1ResponseContent
                ``409`` DspConflictExceptionV1ResponseContent
                ``415`` DspUnsupportedMediaTypeExceptionV1ResponseContent
                ``429`` DspTooManyRequestsExceptionV1ResponseContent
                ``500`` DspInternalServerExceptionV1ResponseContent
        """
        request_type = ('application/vnd.createcombinedaudiencerequestbody.v'
                        + version + '+json')
        accept = ('application/vnd.createcombinedaudienceresponse.v'
                  + version + '+json')
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/audiences/combinedAudiences/{}', method='GET',
                 headers=['Amazon-Advertising-API-ClientId', 'Amazon-Advertising-API-Scope'])
    def get_combined_audience(self, audienceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Gets details of an existing combined audience. Read only.

        Operation ID: ``GetCombinedAudienceDetails``

        Path Parameters
            audienceId (str, required): The combined audience identifier.

        Query Parameters
            advertiserId (str, required): The DSP advertiser ID (Rodeo Entity ID).

        Headers
            Amazon-Advertising-API-ClientId (str, required): Client identifier.
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Accept: application/vnd.getcombinedaudiencedetailsresponse.v1+json (set automatically)

        Returns
            ApiResponse: ``200`` with GetCombinedAudienceDetailsResponseContent.
                - audienceId (str): Audience segment identifier.
                - audienceName (str): Audience name.
                - category (str): Audience segment category.
                - subCategory (str, optional): Audience segment sub-category.
                - description (str): Audience description.
                - createDate (str): ISO timestamp of creation.
                - updateDate (str): ISO timestamp of last update.
                - status (AUDIENCESTATUS): Enum - ACTIVE, ARCHIVED, etc.
                - expression (Expression): The audience targeting expression used.
                - fees (list[Fee], optional): Fees that apply to this segment.
                - forecast (ExternalAudienceForecast, optional): Forecast data with buckets.
            Error responses:
                ``400`` DspBadRequestExceptionV1ResponseContent
                ``401`` DspUnauthorizedExceptionV1ResponseContent
                ``403`` DspForbiddenExceptionV1ResponseContent
                ``404`` DspNotFoundExceptionV1ResponseContent
                ``409`` DspConflictExceptionV1ResponseContent
                ``415`` DspUnsupportedMediaTypeExceptionV1ResponseContent
                ``429`` DspTooManyRequestsExceptionV1ResponseContent
                ``500`` DspInternalServerExceptionV1ResponseContent
        """
        accept = ('application/vnd.getcombinedaudiencedetailsresponse.v'
                  + version + '+json')
        headers = {'Accept': accept}
        return self._request(fill_query_params(kwargs.pop('path'), audienceId),
                             params=kwargs, headers=headers)