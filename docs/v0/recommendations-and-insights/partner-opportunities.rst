.. _recommendations-partner-opportunities:

Partner opportunities
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/partner-opportunities
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PartnerOpportunities_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PartnerOpportunities_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.partner_opportunities.PartnerOpportunities``

Partner opportunities operations.

.. autoclass:: ad_api.api.partner_opportunities.PartnerOpportunities
   :noindex:
   :no-members:

.. _recommendations-list-opportunities:

list_opportunities
------------------

GET /partnerOpportunities -- partnerOpportunitiesListOpportunities

.. automethod:: ad_api.api.partner_opportunities.PartnerOpportunities.list_opportunities
   :noindex:

.. _recommendations-summarize-opportunities:

summarize_opportunities
-----------------------

GET /partnerOpportunities/summary -- partnerOpportunitiesSummarizeOpportunities

.. automethod:: ad_api.api.partner_opportunities.PartnerOpportunities.summarize_opportunities
   :noindex:

.. _recommendations-get-application-status:

get_application_status
----------------------

POST /partnerOpportunities/{partnerOpportunityId}/applicationStatus -- partnerOpportunitiesApplicationStatus

.. automethod:: ad_api.api.partner_opportunities.PartnerOpportunities.get_application_status
   :noindex:

.. _recommendations-apply-opportunity:

apply_opportunity
-----------------

POST /partnerOpportunities/{partnerOpportunityId}/apply -- partnerOpportunitiesApply

.. automethod:: ad_api.api.partner_opportunities.PartnerOpportunities.apply_opportunity
   :noindex:

.. _recommendations-get-opportunity-file:

get_opportunity_file
--------------------

GET /partnerOpportunities/{partnerOpportunityId}/file -- partnerOpportunitiesGetOpportunityFile

.. automethod:: ad_api.api.partner_opportunities.PartnerOpportunities.get_opportunity_file
   :noindex:
