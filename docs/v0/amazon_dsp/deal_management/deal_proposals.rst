Deal proposals
==============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/deal-proposals
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealProposals_prod_3p.json

Proposals, proposed deals and their revisions, with the sources and publisher products they can come from.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    deal_proposals/list_proposals
    deal_proposals/create_proposals
    deal_proposals/update_proposals
    deal_proposals/batch_transaction_proposals
    deal_proposals/update_proposal_status
    deal_proposals/list_proposal_sources
    deal_proposals/list_proposal_source_publishers
    deal_proposals/list_proposal_source_products
    deal_proposals/list_proposal_source_offerings
    deal_proposals/rate_publisher_product
    deal_proposals/list_amazon_media_signal_collections
    deal_proposals/list_proposed_deals
    deal_proposals/create_proposed_deals
    deal_proposals/update_proposed_deals
    deal_proposals/calculate_deal_impressions
    deal_proposals/update_proposed_deal_status
    deal_proposals/create_deal_revisions
    deal_proposals/update_deal_revisions
    deal_proposals/delete_deal_revisions

.. autoclass:: ad_api.api.dsp.DspDealProposals
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/inventory/proposals/list``
         - ``list_proposals``
         - ``200``
       * - ``POST /dsp/inventory/proposals``
         - ``create_proposals``
         - ``207``
       * - ``PUT /dsp/inventory/proposals``
         - ``update_proposals``
         - ``207``
       * - ``POST /dsp/inventory/proposals/buyer/batchTransaction``
         - ``batch_transaction_proposals``
         - ``207``
       * - ``PUT /dsp/inventory/proposal/{proposalId}/status``
         - ``update_proposal_status``
         - ``200``
       * - ``POST /dsp/inventory/proposalSources/list``
         - ``list_proposal_sources``
         - ``200``
       * - ``POST /dsp/inventory/proposalSource/{sourceId}/publishers/list``
         - ``list_proposal_source_publishers``
         - ``200``
       * - ``POST /dsp/inventory/proposalSource/{sourceId}/publisherProducts/list``
         - ``list_proposal_source_products``
         - ``200``
       * - ``POST /dsp/inventory/proposalSource/{sourceId}/publisherOfferings/list``
         - ``list_proposal_source_offerings``
         - ``200``
       * - ``POST /dsp/inventory/proposalSource/{sourceId}/publisherProduct/{publisherProductId}/rate``
         - ``rate_publisher_product``
         - ``200``
       * - ``POST /dsp/inventory/proposalSources/amazonMedia/{amazonMediaPublisherId}/signals/collections/list``
         - ``list_amazon_media_signal_collections``
         - ``200``
       * - ``POST /dsp/inventory/proposedDeals/list``
         - ``list_proposed_deals``
         - ``200``
       * - ``POST /dsp/inventory/proposedDeals``
         - ``create_proposed_deals``
         - ``207``
       * - ``PUT /dsp/inventory/proposedDeals``
         - ``update_proposed_deals``
         - ``207``
       * - ``POST /dsp/inventory/proposedDeals/amazonMedia/calculateImpressions``
         - ``calculate_deal_impressions``
         - ``200``
       * - ``PUT /dsp/inventory/proposedDeals/status``
         - ``update_proposed_deal_status``
         - ``207``
       * - ``POST /dsp/inventory/proposedDeals/revisions``
         - ``create_deal_revisions``
         - ``207``
       * - ``PUT /dsp/inventory/proposedDeals/revisions``
         - ``update_deal_revisions``
         - ``207``
       * - ``POST /dsp/inventory/proposedDeals/revisions/delete``
         - ``delete_deal_revisions``
         - ``207``

    ### Notes

    Two media types in the family: ``dspproposalResource`` and ``dspproposedDealResource``, plus ``dspsignalCollectionsResource`` for the Amazon Media signals.

    **207 on the writes**, 200 on the reads and on the status updates.

    ``ClientId`` and ``AccountId`` are required; ``Scope`` is optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDealProposals

        client = DspDealProposals(account='my_account', debug=False)

        res = client.list_proposals(...)
