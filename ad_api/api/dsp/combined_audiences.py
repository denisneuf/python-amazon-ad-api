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

        **version** (str): Media type version (default: "1") [optional]

        **advertiserId** (str): The DSP advertiser ID (Rodeo Entity ID) [required]

        Request Body [Required]
            Media type: ``application/vnd.createcombinedaudiencerequestbody.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - **Yes**
                 - Combined audience name, 1-128 chars.
               * - **description**
                 - str
                 - **Yes**
                 - Combined audience description, 1-1000 chars.
               * - **idempotencyKey**
                 - str
                 - **Yes**
                 - Unique UUID (format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx).
               * - **inputExpression**
                 - object
                 - **Yes**
                 - The audience targeting expression.
               * - **inputExpression.audienceTargetingExpression**
                 - object
                 - **Yes**
                 - Audience targeting expression.
               * - **inputExpression.audienceTargetingExpression.audiences**
                 - list[object]
                 - **Yes**
                 - Array of audience objects (min 1, max 100).
               * - **inputExpression.audienceTargetingExpression.audiences[].audienceId**
                 - str
                 - **Yes**
                 - Audience ID from audiences/list.
               * - **inputExpression.audienceTargetingExpression.audiences[].groupId**
                 - str
                 - **Yes**
                 - Customer-provided group identifier (not stored).
               * - **inputExpression.audienceTargetingExpression.audiences[].negative**
                 - bool
                 - **Yes**
                 - true = exclude, false = include. Only one state per groupId.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.createcombinedaudienceresponse.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **audienceId**
                 - str
                 - Created combined audience identifier.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500`` as application/json Error object.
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

        **audienceId** (str): The combined audience identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **advertiserId** (str): The DSP advertiser ID (Rodeo Entity ID) [required]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.getcombinedaudiencedetailsresponse.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **audienceId**
                 - str
                 - Audience segment identifier.
               * - **audienceName**
                 - str
                 - Audience name.
               * - **category**
                 - str
                 - Audience segment category.
               * - **subCategory**
                 - str
                 - Audience segment sub-category.
               * - **description**
                 - str
                 - Audience description.
               * - **createDate**
                 - str
                 - ISO timestamp of creation.
               * - **updateDate**
                 - str
                 - ISO timestamp of last update.
               * - **status**
                 - str
                 - Audience status (e.g., ``ACTIVE``, ``ARCHIVED``).
               * - **expression**
                 - object
                 - The audience targeting expression used.
               * - **fees**
                 - list
                 - Fees that apply to this segment (optional).
               * - **forecast**
                 - object
                 - Forecast data with buckets (optional).

        Error responses: ``400``, ``401``, ``403``, ``404``, ``409``, ``415``, ``429``, ``500`` as application/json Error object.
        """
        accept = ('application/vnd.getcombinedaudiencedetailsresponse.v'
                  + version + '+json')
        headers = {'Accept': accept}
        return self._request(fill_query_params(kwargs.pop('path'), audienceId),
                             params=kwargs, headers=headers)