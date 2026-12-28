Deal Proposals
==============

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-deal-props <https://advertising.amazon.com/API/docs/en-us/dsp-deal-props>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealProposals_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealProposals_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.deal_proposals.DspDealProposals``

.. autoclass:: ad_api.api.dsp.deal_proposals.DspDealProposals
   :noindex:
   :no-members:

.. _dsp-deal-props-list-proposal-source-offerings:

list_proposal_source_offerings
------------------------------

POST /dsp/inventory/proposalSource/{sourceId}/publisherOfferings/list -- ListPublisherOfferings

Retrieves a list of products offered by a publisher.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposal_source_offerings
   :noindex:

.. _dsp-deal-props-create-deal-revisions:

create_deal_revisions
---------------------

POST /dsp/inventory/proposedDeals/revisions -- CreateProposedDealsRevisions

Creates proposed deal revisions as draft. Only approved deals can be revised.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.create_deal_revisions
   :noindex:

.. _dsp-deal-props-delete-deal-revisions:

delete_deal_revisions
---------------------

POST /dsp/inventory/proposedDeals/revisions/delete -- DeleteProposedDealsRevisions

Deletes deal revisions from Deal Builder system.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.delete_deal_revisions
   :noindex:

.. _dsp-deal-proposals-proposal-tag:

Proposal
--------

.. _dsp-deal-props-create-proposals:

create_proposals
~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposals -- CreateProposals

Creates proposals. By submitting this proposal, you agree to fulfill these proposed deals through Amazon DSP. Proposals cannot be deleted once submitted.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.create_proposals
   :noindex:

.. _dsp-deal-props-update-proposals:

update_proposals
~~~~~~~~~~~~~~~~

PUT /dsp/inventory/proposals -- UpdateProposals

Updates existing proposals.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.update_proposals
   :noindex:

.. _dsp-deal-props-batch-transaction-proposals:

batch_transaction_proposals
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposals/buyer/batchTransaction -- BuyerBatchTransaction

Saves or updates proposal and proposed deal records in a single transaction. DealBuilder uses this API to store the buyer's response and start or continue the approval workflow.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.batch_transaction_proposals
   :noindex:

.. _dsp-deal-props-list-proposals:

list_proposals
~~~~~~~~~~~~~~

POST /dsp/inventory/proposals/list -- ListProposals

Retrieves a list of proposals matching the specified filters.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposals
   :noindex:

.. _dsp-deal-proposals-proposal-source-tag:

Proposal Source
---------------

.. _dsp-deal-props-list-proposal-sources:

list_proposal_sources
~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposalSources/list -- ListProposalSources

Retrieves a list of proposal sources (publishers) available for deal creation.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposal_sources
   :noindex:

.. _dsp-deal-proposals-proposal-status-tag:

Proposal Status
---------------

.. _dsp-deal-props-update-proposal-status:

update_proposal_status
~~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/inventory/proposal/{proposalId}/status -- UpdateProposalStatus

Updates a proposal status by either submitting the proposal and all attached deals or canceling them.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.update_proposal_status
   :noindex:

.. _dsp-deal-props-batch-transaction-proposal-status:

batch_transaction_proposals
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposals/buyer/batchTransaction -- BuyerBatchTransaction

Same endpoint as Proposal tag, listed under Proposal Status in vendor sidebar.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.batch_transaction_proposals
   :noindex:

.. _dsp-deal-proposals-proposed-deal-tag:

Proposed Deal
-------------

.. _dsp-deal-props-create-proposed-deals:

create_proposed_deals
~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposedDeals -- CreateProposedDeals

Creates proposed deals within a proposal.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.create_proposed_deals
   :noindex:

.. _dsp-deal-props-update-proposed-deals:

update_proposed_deals
~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/inventory/proposedDeals -- UpdateProposedDeals

Updates existing proposed deals.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.update_proposed_deals
   :noindex:

.. _dsp-deal-props-calculate-deal-impressions:

calculate_deal_impressions
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposedDeals/amazonMedia/calculateImpressions -- CalculateDealImpressions

Calculates estimated impressions for a deal based on targeting and budget.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.calculate_deal_impressions
   :noindex:

.. _dsp-deal-props-list-proposed-deals:

list_proposed_deals
~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposedDeals/list -- ListProposedDeals

Retrieves a list of proposed deals matching the specified filters.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposed_deals
   :noindex:

.. _dsp-deal-props-batch-transaction-proposed-deal:

batch_transaction_proposals
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposals/buyer/batchTransaction -- BuyerBatchTransaction

Same transaction endpoint, listed under Proposed Deal tag in vendor sidebar.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.batch_transaction_proposals
   :noindex:

.. _dsp-deal-proposals-proposed-deal-status-tag:

Proposed Deal Status
--------------------

.. _dsp-deal-props-update-proposed-deal-status:

update_proposed_deal_status
~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/inventory/proposedDeals/status -- UpdateProposedDealsStatuses

Updates the status of proposed deals.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.update_proposed_deal_status
   :noindex:

.. _dsp-deal-props-batch-transaction-proposed-deal-status:

batch_transaction_proposals
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposals/buyer/batchTransaction -- BuyerBatchTransaction

Same transaction endpoint, listed under Proposed Deal Status tag in vendor sidebar.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.batch_transaction_proposals
   :noindex:

.. _dsp-deal-proposals-publisher-tag:

Publisher
---------

.. _dsp-deal-props-list-proposal-source-publishers:

list_proposal_source_publishers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposalSource/{sourceId}/publishers/list -- ListPublishers

Retrieves publishers for a specific proposal source.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposal_source_publishers
   :noindex:

.. _dsp-deal-proposals-publisher-product-tag:

Publisher Product
-----------------

.. _dsp-deal-props-rate-publisher-product:

rate_publisher_product
~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposalSource/{sourceId}/publisherProduct/{publisherProductId}/rate -- GetPublisherProductRate

Retrieves the rate for a publisher product.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.rate_publisher_product
   :noindex:

.. _dsp-deal-props-list-proposal-source-products:

list_proposal_source_products
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposalSource/{sourceId}/publisherProducts/list -- ListPublisherProducts

Retrieves products offered by a specific proposal source.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_proposal_source_products
   :noindex:

.. _dsp-deal-proposals-signal-collection-tag:

Signal Collection
-----------------

.. _dsp-deal-props-list-amazon-media-signal-collections:

list_amazon_media_signal_collections
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/proposalSources/amazonMedia/{amazonMediaPublisherId}/signals/collections/list -- ListAmazonMediaSignalsCollections

Retrieves Amazon Media signal collections for a specific publisher.

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.list_amazon_media_signal_collections
   :noindex:

.. _dsp-deal-props-update-deal-revisions:

update_deal_revisions
~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/inventory/proposedDeals/revisions -- UpdateProposedDealsRevisions

Updates proposed deal revisions.

.. note::
   En el vendor sidebar, esta operación aparece bajo el tag **Signal Collection** (no bajo Deal Revisions).

.. automethod:: ad_api.api.dsp.deal_proposals.DspDealProposals.update_deal_revisions
   :noindex: