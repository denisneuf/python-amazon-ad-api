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
    """

    @sp_endpoint('/dsp/inventory/proposals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists proposals. Read only.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the proposals.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        - ``proposalId`` (str): the proposal. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the sources.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the publishers.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the offerings.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the rate.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the collections.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the deals.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the impression estimate.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
