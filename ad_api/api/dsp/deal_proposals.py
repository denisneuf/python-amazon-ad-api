"""Deal proposals /dsp/inventory/proposal*.

Contract: Deal Proposals 3.0. Eighteen operations over sixteen paths, in two
families: proposals (``dspproposalResource``) and proposed deals
(``dspproposedDealResource``). Signals have a third,
``dspsignalCollectionsResource``.

**207 on the writes**, 200 on the reads and on the status updates.
``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are required,
``Scope`` is optional.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDealProposals(Client):
    r"""Deal proposals - /dsp/inventory/proposal*

    Documentation: https://advertising.amazon.com/API/docs/en-us/deal-proposals

    Three resource families:
    - ``dspproposalResource`` — proposals (CRUD, list, batch transactions, status)
    - ``dspproposedDealResource`` — proposed deals (CRUD, impressions, status, revisions)
    - ``dspsignalCollectionsResource`` — Amazon Media signal collections

    All endpoints use vendor media types with version (default v1).
    Requires ``Amazon-Ads-AccountId``, ``Amazon-Advertising-API-ClientId``; ``Scope`` optional.
    Write endpoints return **207 Multi-Status**; reads return **200**.
    """

    @sp_endpoint('/dsp/inventory/proposals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists proposals. Read only.

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]
            | **filters** (object): Filter criteria for proposals. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalsListResponse``.
            | **proposals** (list): Array of proposal objects.
            |   Each: **proposalId** (str), **name** (str), **status** (str), **sellerId** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates proposals.

        Request Body [Required]
            Media type: ``application/vnd.dspproposalResource.v{version}+json``
            | **proposals** (list[object]): Array of proposal objects to create. [required]
            |   Each: **name** (str), **sellerId** (str), **flightStartDate** (str), **flightEndDate** (str).
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposalsCreateResponse``.
            | **proposals** (list): Array of created proposal objects with status.
            |   Each: **proposalId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates proposals in bulk.

        Request Body [Required]
            Media type: ``application/vnd.dspproposalResource.v{version}+json``
            | **proposals** (list[object]): Array of proposal objects to update. [required]
            |   Each: **proposalId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str). [required]
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposalsUpdateResponse``.
            | **proposals** (list): Array of updated proposal objects with status.
            |   Each: **proposalId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals/buyer/batchTransaction', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def batch_transaction_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Applies a batch transaction to proposals: accept, reject or counter in bulk.

        Request Body [Required]
            Media type: ``application/vnd.dspproposalResource.v{version}+json``
            | **transactions** (list[object]): Array of transaction objects. [required]
            |   Each: **proposalId** (str), **action** (str): ``ACCEPT``, ``REJECT``, ``COUNTER``. [required]
            |   Each: **counterTerms** (object): Terms for counter action. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposalsBatchTransactionResponse``.
            | **transactions** (list): Array of transaction results.
            |   Each: **proposalId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposal/{}/status', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposal_status(self, proposalId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Moves a proposal to a new status.

        Path Parameters
            | **proposalId** (str): The proposal identifier. [required]

        Request Body [Required]
            Media type: ``application/vnd.dspproposalResource.v{version}+json``
            | **status** (str): New status. Enum: ``DRAFT``, ``NEGOTIATING``, ``ACCEPTED``, ``REJECTED``, ``EXPIRED``. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalStatusResponse``.
            | **proposalId** (str): Proposal identifier.
            | **status** (str): Updated status.
            | **updatedAt** (str): ISO 8601 timestamp.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), proposalId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSources/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_sources(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the sources a proposal can come from. Read only.

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalSourceResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalSourcesListResponse``.
            | **sources** (list): Array of source objects.
            |   Each: **sourceId** (str), **name** (str), **type** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publishers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_publishers(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publishers of a source. Read only.

        Path Parameters
            | **sourceId** (str): The proposal source identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalSourceResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalSourcePublishersListResponse``.
            | **publishers** (list): Array of publisher objects.
            |   Each: **publisherId** (str), **name** (str), **type** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), sourceId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherProducts/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_products(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publisher products of a source. Read only.

        Path Parameters
            | **sourceId** (str): The proposal source identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalSourceResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalSourceProductsListResponse``.
            | **products** (list): Array of product objects.
            |   Each: **productId** (str), **name** (str), **description** (str), **rateType** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), sourceId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherOfferings/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_offerings(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publisher offerings of a source. Read only.

        Path Parameters
            | **sourceId** (str): The proposal source identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalSourceResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposalSourceOfferingsListResponse``.
            | **offerings** (list): Array of offering objects.
            |   Each: **offeringId** (str), **productId** (str), **rate** (object), **targeting** (object).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), sourceId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherProduct/{}/rate', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def rate_publisher_product(self, sourceId, publisherProductId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the rate of a publisher product. Read only despite the POST.

        Path Parameters
            | **sourceId** (str): The proposal source identifier. [required]
            | **publisherProductId** (str): The publisher product identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspproposalSourceResource.v{version}+json``
            | **targeting** (object): Targeting criteria for rate calculation. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``PublisherProductRateResponse``.
            | **productId** (str): Product identifier.
            | **rate** (object): Rate details (amount, currency, type).
            | **validity** (object): Rate validity period.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), sourceId, publisherProductId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSources/amazonMedia/{}/signals/collections/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_amazon_media_signal_collections(self, amazonMediaPublisherId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the signal collections of an Amazon Media publisher. Read only.

        Its media type is ``dspsignalCollectionsResource``, not the proposal one.

        Path Parameters
            | **amazonMediaPublisherId** (str): The Amazon Media publisher identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspsignalCollectionsResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``SignalCollectionsListResponse``.
            | **collections** (list): Array of signal collection objects.
            |   Each: **collectionId** (str), **name** (str), **description** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspsignalCollectionsResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), amazonMediaPublisherId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists proposed deals. Read only.

        Request Body [Optional]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]
            | **filters** (object): Filter criteria for proposed deals. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``ProposedDealsListResponse``.
            | **proposedDeals** (list): Array of proposed deal objects.
            |   Each: **proposedDealId** (str), **proposalId** (str), **name** (str), **status** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates proposed deals.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **proposedDeals** (list[object]): Array of proposed deal objects to create. [required]
            |   Each: **proposalId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str). [required]
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposedDealsCreateResponse``.
            | **proposedDeals** (list): Array of created proposed deal objects with status.
            |   Each: **proposedDealId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates proposed deals in bulk.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **proposedDeals** (list[object]): Array of proposed deal objects to update. [required]
            |   Each: **proposedDealId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str). [required]
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposedDealsUpdateResponse``.
            | **proposedDeals** (list): Array of updated proposed deal objects with status.
            |   Each: **proposedDealId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/amazonMedia/calculateImpressions', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def calculate_deal_impressions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Estimates the impressions of a proposed deal. Read only.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **proposedDeal** (object): Proposed deal object for impression estimation. [required]
            |   **proposalId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str).
            |   **budget** (object), **targeting** (object), **creativeIds** (list[str]).

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``DealImpressionsResponse``.
            | **estimatedImpressions** (int): Estimated impression count.
            | **estimatedSpend** (object): Estimated spend (amount, currency).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/status', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposed_deal_status(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Moves proposed deals to a new status.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **statusUpdates** (list[object]): Array of status update objects. [required]
            |   Each: **proposedDealId** (str), **status** (str): ``DRAFT``, ``NEGOTIATING``, ``ACCEPTED``, ``REJECTED``. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``ProposedDealsStatusResponse``.
            | **statusUpdates** (list): Array of status update results.
            |   Each: **proposedDealId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates revisions of proposed deals.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **revisions** (list[object]): Array of revision objects to create. [required]
            |   Each: **proposedDealId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str). [required]
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``DealRevisionsCreateResponse``.
            | **revisions** (list): Array of created revision objects with status.
            |   Each: **revisionId** (str), **proposedDealId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates deal revisions.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **revisions** (list[object]): Array of revision objects to update. [required]
            |   Each: **revisionId** (str), **name** (str), **flightStartDate** (str), **flightEndDate** (str). [required]
            |   Each: **budget** (object), **targeting** (object), **creativeIds** (list[str]). [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``DealRevisionsUpdateResponse``.
            | **revisions** (list): Array of updated revision objects with status.
            |   Each: **revisionId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Deletes deal revisions. A POST with ``/delete``.

        Request Body [Required]
            Media type: ``application/vnd.dspproposedDealResource.v{version}+json``
            | **revisionIds** (list[str]): Array of revision IDs to delete. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``DealRevisionsDeleteResponse``.
            | **revisions** (list): Array of deletion results.
            |   Each: **revisionId** (str), **status** (str), **errors** (list).
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
