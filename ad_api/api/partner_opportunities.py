"""Partner Opportunities /partnerOpportunities.

Contract: Partner Opportunities 3.0. Five routes, all of them identifying the
caller with ``Amazon-Advertising-API-Manager-Account``, the header the client
already sends from ``manager_account_id``.

Every response and every request body uses
``application/vnd.partneropportunity.v<n>+json``. The contract publishes v1,
v1.1 and v1.2; the media type is built in the method body from the ``version``
argument, and ``/partnerOpportunities/summary`` only exists from v1.1 on.

``/partnerOpportunities/{partnerOpportunityId}/apply`` is asynchronous: it
answers 202 and the result is read through ``applicationStatus``. Both take the
same body, and the contract says its members come from the opportunity data file.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class PartnerOpportunities(Client):
    r"""Partner Opportunities - /partnerOpportunities

    Documentation: https://advertising.amazon.com/API/docs/en-us/partner-opportunities
    """

    @sp_endpoint('/partnerOpportunities', method='GET',
                 headers=['Amazon-Advertising-API-Manager-Account'])
    def list_opportunities(self, version: float = 1, **kwargs) -> ApiResponse:
        r"""
        Lists the opportunities for the partner making the request. Read only.

        Keyword Args

        - ``version`` (float): media type version, 1, 1.1 or 1.2. Defaults to 1.
        - ``maxResults`` (int): page size. [optional]
        - ``nextToken`` (str): pagination token. [optional]
        - ``locale`` (str): e.g. ``en_US``. [optional]
        - ``retrieveTranslationKeys`` (bool): also return translation keys. [optional]
        - ``advertiserId`` (str): narrow to one advertiser. [optional]
        - ``profileId`` (str): narrow to one profile. [optional]
        - ``audience`` (str): ``PARTNER``, ``PARTNER_MANAGED_ADVERTISERS`` or
          ``PARTNER_MANAGED_AD_BUSINESS``. [optional]
        - ``objectiveType`` (str): filter by objective. [optional]
        - ``product`` (str): filter by product. [optional]
        - ``selector`` (str): ``'manager_account_id'``. [optional]

        Returns
            ApiResponse with ``opportunities``, ``totalResults``, ``nextToken``,
            ``prevToken``, ``firstToken`` and ``lastToken``.
        """
        schema = 'application/vnd.partneropportunity.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    @sp_endpoint('/partnerOpportunities/summary', method='GET',
                 headers=['Amazon-Advertising-API-Manager-Account'])
    def summarize_opportunities(self, version: float = 1, **kwargs) -> ApiResponse:
        r"""
        Gets aggregated information about every opportunity of the partner.
        Read only. Supported from v1.1 of the media type on.

        Keyword Args

        - ``version`` (float): media type version, 1, 1.1 or 1.2. Defaults to 1.
        - ``audience`` (str): the same filter as the list. [optional]
        - ``objectiveType`` (str): filter by objective. [optional]
        - ``product`` (str): filter by product. [optional]
        - ``selector`` (str): ``'manager_account_id'``. [optional]

        Returns
            ApiResponse with ``opportunitiesCount``,
            ``opportunitiesWithDataCount``, ``uniqueAdvertiserApproximateCount``
            and the three available-filter lists.
        """
        schema = 'application/vnd.partneropportunity.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    @sp_endpoint('/partnerOpportunities/{}/apply', method='POST',
                 headers=['Amazon-Advertising-API-Manager-Account'])
    def apply_opportunity(self, partnerOpportunityId, version: float = 1, **kwargs) -> ApiResponse:
        r"""
        Applies a set of recommendations from one opportunity. It is
        asynchronous: answers 202, and the result is read with
        ``get_application_status``.

        Path Parameters

        - ``partnerOpportunityId`` (str): the opportunity. [required]

        Request Body [Required]
            | **advertiserType** (str): ``SELLER`` or ``VENDOR``.
            | **encryptedAdvertiserId** (str).
            | **entityId** (str).
            | **marketplace** (str): e.g. ``ES``, ``US``, ``UK``.
            | **recommendationIds** (list): the recommendations to apply.
            | All five come from the opportunity data file.

        Keyword Args

        - ``version`` (float): media type version, 1, 1.1 or 1.2. Defaults to 1.
        - ``selector`` (str): ``'manager_account_id'``. [optional]

        Returns
            ApiResponse, 202 accepted. On 400 or 422 the body names the failures.
        """
        schema = 'application/vnd.partneropportunity.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), partnerOpportunityId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/partnerOpportunities/{}/applicationStatus', method='POST',
                 headers=['Amazon-Advertising-API-Manager-Account'])
    def get_application_status(self, partnerOpportunityId, version: float = 1, **kwargs) -> ApiResponse:
        r"""
        Reads the status of recommendations already applied from one
        opportunity.

        Path Parameters

        - ``partnerOpportunityId`` (str): the opportunity. [required]

        Request Body [Required]
            | The same five members as ``apply_opportunity``:
            | **advertiserType**, **encryptedAdvertiserId**, **entityId**,
            | **marketplace** and **recommendationIds**.

        Keyword Args

        - ``version`` (float): media type version, 1, 1.1 or 1.2. Defaults to 1.
        - ``selector`` (str): ``'manager_account_id'``. [optional]

        Returns
            ApiResponse with ``statuses``: each entry has ``campaignId``,
            ``recommendationId`` and ``status`` (``FAILED``, ``IN_PROGRESS``,
            ``PUBLISHED``, ``REJECTED``, ``SUCCESS``).
        """
        schema = 'application/vnd.partneropportunity.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), partnerOpportunityId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/partnerOpportunities/{}/file', method='GET',
                 headers=['Amazon-Advertising-API-Manager-Account'])
    def get_opportunity_file(self, partnerOpportunityId, version: float = 1, **kwargs) -> ApiResponse:
        r"""
        Gets a 307 redirect to the opportunity data file, as CSV. The redirect
        goes to a presigned URL that expires in 15 minutes.

        Path Parameters

        - ``partnerOpportunityId`` (str): the opportunity. [required]

        Keyword Args

        - ``version`` (float): media type version, 1, 1.1 or 1.2. Defaults to 1.
        - ``fileFormat`` (str): the format asked for. [optional]
        - ``selector`` (str): ``'manager_account_id'``. [optional]

        Returns
            ApiResponse. The redirect is in the headers; ``dataUrl`` inside an
            opportunity carries the same link.
        """
        schema = 'application/vnd.partneropportunity.v' + str(version) + '+json'
        headers = {'Accept': schema}
        return self._request(fill_query_params(kwargs.pop('path'), partnerOpportunityId),
                             params=kwargs, headers=headers)
