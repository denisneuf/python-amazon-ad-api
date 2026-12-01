Partner Opportunities
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/partner-opportunities
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PartnerOpportunities_prod_3p.json

Opportunities are actionable insights for partners, aimed at the advertisers
they manage. Five routes under ``/partnerOpportunities``, all of them identifying
the caller with ``Amazon-Advertising-API-Manager-Account``, the header the client
already sends from ``manager_account_id``.

.. note::

    The route set is ``GET /partnerOpportunities`` (paginated list),
    ``GET /partnerOpportunities/summary`` (aggregates, only from v1.1 of the
    media type), ``POST /partnerOpportunities/{partnerOpportunityId}/apply``,
    ``POST /partnerOpportunities/{partnerOpportunityId}/applicationStatus`` and
    ``GET /partnerOpportunities/{partnerOpportunityId}/file``.

    ``apply`` is asynchronous: it answers 202 and the outcome is read with
    ``applicationStatus``. Both take the same body -- ``advertiserType``,
    ``encryptedAdvertiserId``, ``entityId``, ``marketplace`` and
    ``recommendationIds`` -- and the contract says those members come from the
    opportunity data file.

    ``file`` answers 307 to a presigned URL that expires in fifteen minutes. The
    same link arrives as ``dataUrl`` inside each opportunity.

    Every request and response uses
    ``application/vnd.partneropportunity.v<n>+json``. The contract publishes v1,
    v1.1 and v1.2; the media type is built from the ``version`` argument, which
    defaults to 1.

    What is not proven: the two read routes answer 403 "Partner account not
    recognized" on the test account, which is an advertiser, not a partner. The
    code follows the contract and was checked offline route by route, but no
    route of this family has answered 200 here.

.. toctree::
    :maxdepth: 1
    :hidden:

    Partner Opportunities <../api/partner_opportunities>
