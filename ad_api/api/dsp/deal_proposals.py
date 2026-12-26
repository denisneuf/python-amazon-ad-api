"""Deal proposals /dsp/inventory/proposal*.

Contract: Deal Proposals 3.0. Eighteen operations over sixteen paths, in two
families: proposals (``dspproposalResource``) and proposed deals
(``dspproposedDealResource``). Signals have a third,
``dspsignalCollectionsResource``.

**207 on the writes**, 200 on the reads and on the status updates.
Required: ``Amazon-Ads-AccountId``, ``Amazon-Advertising-API-ClientId`` (added by client)
Optional: ``Amazon-Advertising-API-Scope``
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
    Requires ``Amazon-Ads-AccountId`` header. ``Amazon-Advertising-API-ClientId``
    sent by client automatically. ``Amazon-Advertising-API-Scope`` optional.
    Write endpoints return **207 Multi-Status**; reads return **200**.
    """

    @sp_endpoint('/dsp/inventory/proposals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists proposals. Read only.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.
              - **filters** (dict): Filter criteria for proposals.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposals**
                 - list
                 - Array of proposal objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Proposal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposalId**
                 - str
                 - Proposal identifier.
               * - **name**
                 - str
                 - Proposal name.
               * - **status**
                 - str
                 - Proposal status.
               * - **sellerId**
                 - str
                 - Seller identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates proposals.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Creation payload (required)

              - **proposals** (list): Array of proposal objects to create. [required]
                Each:
                - **name** (str): Proposal name.
                - **sellerId** (str): Seller identifier.
                - **flightStartDate** (str): Flight start date (ISO 8601).
                - **flightEndDate** (str): Flight end date (ISO 8601).
                - **budget** (dict): Budget object.
                - **targeting** (dict): Targeting object.
                - **creativeIds** (list[str]): Creative IDs.

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposalResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposals**
                 - list
                 - Array of created proposal objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Created Proposal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposalId**
                 - str
                 - Created proposal identifier.
               * - **status**
                 - str
                 - Creation status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates proposals in bulk.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Update payload (required)

              - **proposals** (list): Array of proposal objects to update. [required]
                Each:
                - **proposalId** (str): Proposal identifier. [required]
                - **name** (str): Proposal name. [required]
                - **flightStartDate** (str): Flight start date. [required]
                - **flightEndDate** (str): Flight end date. [required]
                - **budget** (dict): Budget object. [optional]
                - **targeting** (dict): Targeting object. [optional]
                - **creativeIds** (list[str]): Creative IDs. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposalResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposals**
                 - list
                 - Array of updated proposal objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Updated Proposal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposalId**
                 - str
                 - Proposal identifier.
               * - **status**
                 - str
                 - Update status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposals/buyer/batchTransaction', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def batch_transaction_proposals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Applies a batch transaction to proposals: accept, reject or counter in bulk.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Transaction payload (required)

              - **transactions** (list): Array of transaction objects. [required]
                Each:
                - **proposalId** (str): Proposal identifier. [required]
                - **action** (str): Action to take. Enum: ``ACCEPT``, ``REJECT``, ``COUNTER``. [required]
                - **counterTerms** (dict): Terms for counter action. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposalResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **transactions**
                 - list
                 - Array of transaction results.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Transaction Result** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposalId**
                 - str
                 - Proposal identifier.
               * - **status**
                 - str
                 - Transaction status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposal/{}/status', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposal_status(self, proposalId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Moves a proposal to a new status.

        Keyword Args
            - **proposalId** (str): The proposal identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Status update payload (required)

              - **status** (str): New status. Enum: ``DRAFT``, ``NEGOTIATING``, ``ACCEPTED``, ``REJECTED``, ``EXPIRED``. [required]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposalId**
                 - str
                 - Proposal identifier.
               * - **status**
                 - str
                 - Updated status.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), proposalId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSources/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_sources(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the sources a proposal can come from. Read only.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalSourceResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **sources**
                 - list
                 - Array of source objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Source** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **sourceId**
                 - str
                 - Source identifier.
               * - **name**
                 - str
                 - Source name.
               * - **type**
                 - str
                 - Source type.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publishers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_publishers(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publishers of a source. Read only.

        Keyword Args
            - **sourceId** (str): The proposal source identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalSourceResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **publishers**
                 - list
                 - Array of publisher objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Publisher** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **publisherId**
                 - str
                 - Publisher identifier.
               * - **name**
                 - str
                 - Publisher name.
               * - **type**
                 - str
                 - Publisher type.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), sourceId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherProducts/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_products(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publisher products of a source. Read only.

        Keyword Args
            - **sourceId** (str): The proposal source identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalSourceResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **products**
                 - list
                 - Array of product objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Product** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **productId**
                 - str
                 - Product identifier.
               * - **name**
                 - str
                 - Product name.
               * - **description**
                 - str
                 - Product description.
               * - **rateType**
                 - str
                 - Rate type.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), sourceId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherOfferings/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposal_source_offerings(self, sourceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the publisher offerings of a source. Read only.

        Keyword Args
            - **sourceId** (str): The proposal source identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalSourceResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **offerings**
                 - list
                 - Array of offering objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Offering** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **offeringId**
                 - str
                 - Offering identifier.
               * - **productId**
                 - str
                 - Product identifier.
               * - **rate**
                 - object
                 - Rate details.
               * - **targeting**
                 - object
                 - Targeting criteria.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), sourceId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSource/{}/publisherProduct/{}/rate', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def rate_publisher_product(self, sourceId, publisherProductId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the rate of a publisher product. Read only despite the POST.

        Keyword Args
            - **sourceId** (str): The proposal source identifier (path parameter, required)
            - **publisherProductId** (str): The publisher product identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Rate calculation request [optional]

              - **targeting** (dict): Targeting criteria for rate calculation. [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposalSourceResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **productId**
                 - str
                 - Product identifier.
               * - **rate**
                 - object
                 - Rate details (amount, currency, type).
               * - **validity**
                 - object
                 - Rate validity period.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposalSourceResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), sourceId, publisherProductId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposalSources/amazonMedia/{}/signals/collections/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_amazon_media_signal_collections(self, amazonMediaPublisherId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the signal collections of an Amazon Media publisher. Read only.

        Uses ``dspsignalCollectionsResource`` media type (different from proposals).

        Keyword Args
            - **amazonMediaPublisherId** (str): The Amazon Media publisher identifier (path parameter, required)
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspsignalCollectionsResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **collections**
                 - list
                 - Array of signal collection objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Signal Collection** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **collectionId**
                 - str
                 - Collection identifier.
               * - **name**
                 - str
                 - Collection name.
               * - **description**
                 - str
                 - Collection description.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspsignalCollectionsResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), amazonMediaPublisherId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists proposed deals. Read only.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object [optional]

              - **maxResults** (int): Page size [1,1000], default 100.
              - **nextToken** (str): Pagination token from previous response.
              - **filters** (dict): Filter criteria for proposed deals.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDeals**
                 - list
                 - Array of proposed deal objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Proposed Deal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDealId**
                 - str
                 - Proposed deal identifier.
               * - **proposalId**
                 - str
                 - Proposal identifier.
               * - **name**
                 - str
                 - Deal name.
               * - **status**
                 - str
                 - Deal status.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates proposed deals.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Creation payload (required)

              - **proposedDeals** (list): Array of proposed deal objects to create. [required]
                Each:
                - **proposalId** (str): Proposal identifier. [required]
                - **name** (str): Deal name. [required]
                - **flightStartDate** (str): Flight start date (ISO 8601). [required]
                - **flightEndDate** (str): Flight end date (ISO 8601). [required]
                - **budget** (dict): Budget object. [required]
                - **targeting** (dict): Targeting object. [required]
                - **creativeIds** (list[str]): Creative IDs. [required]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDeals**
                 - list
                 - Array of created proposed deal objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Created Proposed Deal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDealId**
                 - str
                 - Created proposed deal identifier.
               * - **status**
                 - str
                 - Creation status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposed_deals(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates proposed deals in bulk.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Update payload (required)

              - **proposedDeals** (list): Array of proposed deal objects to update. [required]
                Each:
                - **proposedDealId** (str): Proposed deal identifier. [required]
                - **name** (str): Deal name. [required]
                - **flightStartDate** (str): Flight start date. [required]
                - **flightEndDate** (str): Flight end date. [required]
                - **budget** (dict): Budget object. [optional]
                - **targeting** (dict): Targeting object. [optional]
                - **creativeIds** (list[str]): Creative IDs. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDeals**
                 - list
                 - Array of updated proposed deal objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Updated Proposed Deal** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDealId**
                 - str
                 - Proposed deal identifier.
               * - **status**
                 - str
                 - Update status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/amazonMedia/calculateImpressions', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def calculate_deal_impressions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Estimates the impressions of a proposed deal. Read only.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Impression estimation request (required)

              - **proposedDeal** (dict): Proposed deal object for impression estimation. [required]
                - **proposalId** (str): Proposal identifier.
                - **name** (str): Deal name.
                - **flightStartDate** (str): Flight start date.
                - **flightEndDate** (str): Flight end date.
                - **budget** (dict): Budget object.
                - **targeting** (dict): Targeting object.
                - **creativeIds** (list[str]): Creative IDs.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **estimatedImpressions**
                 - int
                 - Estimated impression count.
               * - **estimatedSpend**
                 - object
                 - Estimated spend (amount, currency).

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/status', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_proposed_deal_status(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Moves proposed deals to a new status.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Status update payload (required)

              - **statusUpdates** (list): Array of status update objects. [required]
                Each:
                - **proposedDealId** (str): Proposed deal identifier. [required]
                - **status** (str): New status. Enum: ``DRAFT``, ``NEGOTIATING``, ``ACCEPTED``, ``REJECTED``. [required]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **statusUpdates**
                 - list
                 - Array of status update results.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Status Update Result** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **proposedDealId**
                 - str
                 - Proposed deal identifier.
               * - **status**
                 - str
                 - Updated status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates revisions of proposed deals.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Creation payload (required)

              - **revisions** (list): Array of revision objects to create. [required]
                Each:
                - **proposedDealId** (str): Proposed deal identifier. [required]
                - **name** (str): Revision name. [required]
                - **flightStartDate** (str): Flight start date. [required]
                - **flightEndDate** (str): Flight end date. [required]
                - **budget** (dict): Budget object. [required]
                - **targeting** (dict): Targeting object. [required]
                - **creativeIds** (list[str]): Creative IDs. [required]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisions**
                 - list
                 - Array of created revision objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Created Revision** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisionId**
                 - str
                 - Created revision identifier.
               * - **proposedDealId**
                 - str
                 - Proposed deal identifier.
               * - **status**
                 - str
                 - Creation status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates deal revisions.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Update payload (required)

              - **revisions** (list): Array of revision objects to update. [required]
                Each:
                - **revisionId** (str): Revision identifier. [required]
                - **name** (str): Revision name. [required]
                - **flightStartDate** (str): Flight start date. [required]
                - **flightEndDate** (str): Flight end date. [required]
                - **budget** (dict): Budget object. [optional]
                - **targeting** (dict): Targeting object. [optional]
                - **creativeIds** (list[str]): Creative IDs. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisions**
                 - list
                 - Array of updated revision objects with status.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Updated Revision** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisionId**
                 - str
                 - Revision identifier.
               * - **status**
                 - str
                 - Update status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/proposedDeals/revisions/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_deal_revisions(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Deletes deal revisions. A POST with ``/delete``.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Deletion payload (required)

              - **revisionIds** (list[str]): Array of revision IDs to delete. [required]

        Returns
            ApiResponse: ``207`` Multi-Status. Response media type: ``application/vnd.dspproposedDealResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisions**
                 - list
                 - Array of deletion results.
               * - **nextToken**
                 - str
                 - Pagination token (if applicable).
               * - **totalResults**
                 - int
                 - Total matching results.

            **Deletion Result** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **revisionId**
                 - str
                 - Revision identifier.
               * - **status**
                 - str
                 - Deletion status.
               * - **errors**
                 - list
                 - Errors if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproposedDealResource.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
