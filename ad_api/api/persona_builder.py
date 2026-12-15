"""Persona Builder API /insights.

Contract: Persona Builder API 3.0. Five routes, all of them ``POST`` and all of
them under ``/insights``. Each one takes an audience expression, a persona, and
returns aggregated insights for it. An advertiser can then save that expression
to DSP as a combined audience.

The parent is *Recommendations & insights*, next to *Partner opportunities* and
*Overlapping audiences*.

Every route has its **own pair** of media types: the request body one names the
input expression and the response one names the insights. They are not a single
``vnd.<family>.v<n>`` pair, so each method builds both from its own strings.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class PersonaBuilder(Client):
    r"""Persona Builder API - /insights

    Documentation: https://advertising.amazon.com/API/docs/en-us/persona-builder
    """

    @sp_endpoint('/insights/bandedSize', method='POST',
                 headers=['Amazon-Advertising-AccountId'])
    def post_banded_size(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the banded size of the number of unique customers inside the expression.
        Read only.

        Request Body [Required]
            | **audienceTargetingExpression** (dict): the persona, groups of
            | audiences joined by an intersection and each group by a union.
            | Up to 10 included groups, only 1 excluded, up to 500 ids per group.
            | **countryCodes** (list): ISO alpha-2, one country per request. It
            | is required when the advertiser has no associated country.
            | Supported: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT,
            | JP, MX, NL, PL, SA, SE, SG, TR, US, ZA

        Keyword Args

        - ``advertiserId`` (str): the advertiser, from ``/dsp/advertisers``. [required]
        - ``version`` (int): media type version. Defaults to 1. [optional]

        Returns
            ApiResponse with ``estimatedSize`` (``min`` and ``max``) and ``lastUpdatedAt``.
        """
        request_type = 'application/vnd.bandedsizeinputexpression.v' + str(version) + '+json'
        accept = 'application/vnd.bandedsizeinsights.v' + str(version) + '+json'
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/insights/demographics', method='POST',
                 headers=['Amazon-Advertising-AccountId'])
    def post_demographics(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the demographic composition of the customers inside the expression.
        Read only.

        Request Body [Required]
            | **audienceTargetingExpression** (dict): the persona, groups of
            | audiences joined by an intersection and each group by a union.
            | Up to 10 included groups, only 1 excluded, up to 500 ids per group.
            | **countryCodes** (list): ISO alpha-2, one country per request. It
            | is required when the advertiser has no associated country.
            | Supported: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT,
            | JP, MX, NL, PL, SA, SE, SG, TR, US, ZA

        Keyword Args

        - ``advertiserId`` (str): the advertiser, from ``/dsp/advertisers``. [required]
        - ``version`` (int): media type version. Defaults to 1. [optional]

        Returns
            ApiResponse with the age ranges, education, gender, income and the rest of ``DemographicsResponseContent``.
        """
        request_type = 'application/vnd.demographicinputexpressions.v' + str(version) + '+json'
        accept = 'application/vnd.demographicinsights.v' + str(version) + '+json'
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/insights/primeVideo', method='POST',
                 headers=['Amazon-Advertising-AccountId'])
    def post_prime_video(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the Prime Video consumption of the customers inside the expression: genres, actors and directors.
        Read only.

        Request Body [Required]
            | **audienceTargetingExpression** (dict): the persona, groups of
            | audiences joined by an intersection and each group by a union.
            | Up to 10 included groups, only 1 excluded, up to 500 ids per group.
            | **countryCodes** (list): ISO alpha-2, one country per request. It
            | is required when the advertiser has no associated country.
            | Supported: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT,
            | JP, MX, NL, PL, SA, SE, SG, TR, US, ZA

        Keyword Args

        - ``advertiserId`` (str): the advertiser, from ``/dsp/advertisers``. [required]
        - ``version`` (int): media type version. Defaults to 1. [optional]

        Returns
            ApiResponse with ``PrimeVideoResponseContent``.
        """
        request_type = 'application/vnd.primevideoinputexpressions.v' + str(version) + '+json'
        accept = 'application/vnd.primevideoinsights.v' + str(version) + '+json'
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/insights/topCategoriesPurchased', method='POST',
                 headers=['Amazon-Advertising-AccountId'])
    def post_top_categories_purchased(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the product categories the customers inside the expression buy the most, with pagination.
        Read only.

        Request Body [Required]
            | **audienceTargetingExpression** (dict): the persona, groups of
            | audiences joined by an intersection and each group by a union.
            | Up to 10 included groups, only 1 excluded, up to 500 ids per group.
            | **countryCodes** (list): ISO alpha-2, one country per request. It
            | is required when the advertiser has no associated country.
            | Supported: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT,
            | JP, MX, NL, PL, SA, SE, SG, TR, US, ZA

        Keyword Args

        - ``advertiserId`` (str): the advertiser, from ``/dsp/advertisers``. [required]

        - ``maxResults`` (int): page size. [optional]
        - ``nextToken`` (str): token from a previous answer. [optional]
        - ``version`` (int): media type version. Defaults to 1. [optional]

        Returns
            ApiResponse with the ranked categories and ``nextToken``.
        """
        request_type = 'application/vnd.topcategoriespurchasedinputexpression.v' + str(version) + '+json'
        accept = 'application/vnd.topcategoriespurchasedinsights.v' + str(version) + '+json'
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/insights/topOverlappingAudiences', method='POST',
                 headers=['Amazon-Advertising-AccountId'])
    def post_top_overlapping_audiences(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the audiences that overlap the expression the most, ranked by affinity, with pagination.
        Read only.

        Request Body [Required]
            | **audienceTargetingExpression** (dict): the persona, groups of
            | audiences joined by an intersection and each group by a union.
            | Up to 10 included groups, only 1 excluded, up to 500 ids per group.
            | **countryCodes** (list): ISO alpha-2, one country per request. It
            | is required when the advertiser has no associated country.
            | Supported: AE, AU, BE, BR, CA, DE, EG, ES, FR, GB, IE, IN, IT,
            | JP, MX, NL, PL, SA, SE, SG, TR, US, ZA

        Keyword Args

        - ``advertiserId`` (str): the advertiser, from ``/dsp/advertisers``. [required]

        - ``maxResults`` (int): page size. [optional]
        - ``nextToken`` (str): token from a previous answer. [optional]
        - ``version`` (int): media type version. Defaults to 1. [optional]

        Returns
            ApiResponse with the overlapping audiences and ``nextToken``.
        """
        request_type = 'application/vnd.topoverlappingaudiencesinputexpression.v' + str(version) + '+json'
        accept = 'application/vnd.topoverlappingaudiencesinsights.v' + str(version) + '+json'
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
