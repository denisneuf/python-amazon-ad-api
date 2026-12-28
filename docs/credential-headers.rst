Credential headers
==================

Every request carries ``Amazon-Advertising-API-ClientId`` and
``Authorization: Bearer <token>``. Those two are always sent; they are not
options and are not listed again below.

What varies per route is the identity header: which account the request
acts on. Each route declares the set it takes, and the client sends only
that set.

Identity headers from credentials
---------------------------------

Three identifiers can come from ``credentials.yml``:

.. list-table::
   :header-rows: 1
   :widths: 45 25 30

   * - Header
     - Credentials key
     - Scope
   * - ``Amazon-Advertising-API-Scope``
     - ``profile_id``
     - One marketplace
   * - ``Amazon-Ads-AccountId``
     - ``account_id``
     - All marketplaces
   * - ``Amazon-Advertising-API-Manager-Account``
     - ``manager_account_id``
     - Manager account

Choosing the wrong identifier does not error, it returns different data.
Billing is the clearest case: the same invoice route answers with one
marketplace under ``profile_id`` and with every marketplace under
``account_id``. If a result looks short, check which identifier the route
was called with before suspecting the data.

v0
--

Marking status by family
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 45 25 30

   * - Family
     - Status
     - Marked
   * - Sponsored Products (``sp``)
     - Closed
     - 80 of 81
   * - Amazon Marketing Cloud (``amc``)
     - Complete
     - 85 of 85
   * - Sponsored TV (``st``)
     - Complete
     - 26 of 26
   * - Sponsored Brands (``sb``)
     - Closed
     - 93 of 102
   * - Sponsored Display (``sd``)
     - Closed
     - 74 of 75
   * - Root modules
     - Closed
     - 214 of 230
   * - Amazon DSP (``dsp``)
     - Closed
     - 192 of 192
   * - Spelling variants and rare marks
     - Documented below
     - Counted above

Methods not completed (27)
^^^^^^^^^^^^^^^^^^^^^^^^^^

**Sponsored Products (``sp``)** -- 1 not completed:

.. list-table::
   :header-rows: 1
   :widths: 30 38 42

   * - Class
     - Method
     - Reason
   * - ``BudgetRules``
     - ``get_budget_history``
     - Behind SigV4 (403); this client cannot call it

**Sponsored Brands (``sb``)** -- 9 not completed:

.. list-table::
   :header-rows: 1
   :widths: 30 38 42

   * - Class
     - Method
     - Reason
   * - ``Campaigns``
     - ``list_campaigns``
     - Deprecated v3; no contract
   * - ``Campaigns``
     - ``create_campaigns``
     - Deprecated v3; no contract
   * - ``Campaigns``
     - ``edit_campaigns``
     - Deprecated v3; no contract
   * - ``Campaigns``
     - ``get_campaign``
     - Deprecated v3; no contract
   * - ``Campaigns``
     - ``delete_campaign``
     - Deprecated v3; no contract
   * - ``AdGroups``
     - ``list_ad_groups``
     - Deprecated v3; no contract
   * - ``AdGroups``
     - ``get_ad_group``
     - Deprecated v3; no contract
   * - ``Media``
     - ``create_media``
     - Media upload, behind SigV4 (403)
   * - ``Media``
     - ``complete_media``
     - Media complete, outside its contract

**Sponsored Display (``sd``)** -- 1 not completed:

.. list-table::
   :header-rows: 1
   :widths: 30 38 42

   * - Class
     - Method
     - Reason
   * - ``BudgetRules``
     - ``get_budget_history``
     - No contract operation

**Root modules** -- 16 not completed:

.. list-table::
   :header-rows: 1
   :widths: 40 20 50

   * - Class
     - Methods
     - Reason
   * - ``MarketingMixModeling``
     - 10
     - Behind SigV4 (403)
   * - ``Portfolios`` (old v2)
     - 6
     - Deprecated; no contract

No identity header (``headers=[]``) (88)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

These 88 v0 methods need no identity header, because they list the
identifiers themselves. Profiles does not need Scope.

.. list-table::
   :header-rows: 1
   :widths: 40 40 20

   * - Family
     - Class
     - Methods
   * - Amazon Marketing Cloud (``amc``)
     - ``Administration``
     - 25
   * - Amazon Marketing Cloud (``amc``)
     - ``AdvertiserDataUpload``
     - 14
   * - Amazon Marketing Cloud (``amc``)
     - ``Reporting``
     - 17
   * - Amazon Marketing Cloud (``amc``)
     - ``RuleBasedAudiences``
     - 6
   * - Root modules
     - ``Account``
     - 5
   * - Root modules
     - ``AdLibrary``
     - 2
   * - Root modules
     - ``AdvertisingInvitations``
     - 2
   * - Root modules
     - ``AdvertisingTestAccount``
     - 2
   * - Root modules
     - ``HashedRecords``
     - 1
   * - Root modules
     - ``ManagerAccounts``
     - 4
   * - Root modules
     - ``Profiles``
     - 4
   * - Root modules
     - ``RecordManagement``
     - 5
   * - Amazon DSP (``dsp``)
     - ``DspSeatsManagement``
     - 1

The v0 marking status above is working state, not reference:
it is removed before this documentation replaces the published
one. Every family reads closed or complete, and the rare marks
are documented as they are, in Spelling variants below.

Spelling variants
~~~~~~~~~~~~~~~~~

Some routes declare a variant spelling, and Amazon requires that
exact spelling: the canonical name is not accepted in its place.
These marks are kept and documented as they are:

.. list-table::
   :header-rows: 1
   :widths: 25 40 45

   * - Class
     - Method
     - Header spelling
   * - ``PersonaBuilder``
     - ``post_banded_size``
     - ``Amazon-Advertising-AccountId``
   * - ``PersonaBuilder``
     - ``post_demographics``
     - ``Amazon-Advertising-AccountId``
   * - ``PersonaBuilder``
     - ``post_prime_video``
     - ``Amazon-Advertising-AccountId``
   * - ``PersonaBuilder``
     - ``post_top_categories_purchased``
     - ``Amazon-Advertising-AccountId``
   * - ``PersonaBuilder``
     - ``post_top_overlapping_audiences``
     - ``Amazon-Advertising-AccountId``
   * - ``Stream``
     - ``create_dsp_subscription``
     - ``Amazon-Ads-Account-ID``
   * - ``Stream``
     - ``update_dsp_subscription``
     - ``Amazon-Ads-Account-ID``
   * - ``Stream``
     - ``get_dsp_subscription``
     - ``Amazon-Ads-Account-ID``
   * - ``Stream``
     - ``list_dsp_subscriptions``
     - ``Amazon-Ads-Account-ID``
   * - ``Audiences``
     - ``delete_audiences``
     - ``AdvertiserId``, ``Amazon-Advertising-API-Scope``,
       ``Amazon-Advertising-API-ClientId``
   * - ``Audiences``
     - ``edit_audiences``
     - ``AdvertiserId``, ``Amazon-Advertising-API-Scope``,
       ``Amazon-Advertising-API-ClientId``
   * - ``DspCombinedAudiences``
     - ``create_combined_audience``
     - ``Amazon-Advertising-API-ClientId``,
       ``Amazon-Advertising-API-Scope``
   * - ``DspCombinedAudiences``
     - ``get_combined_audience``
     - ``Amazon-Advertising-API-ClientId``,
       ``Amazon-Advertising-API-Scope``

Headers passed as arguments
~~~~~~~~~~~~~~~~~~~~~~~~~~~

These headers do not come from the credentials: their value belongs
to the call, so they are arguments of the method.

.. list-table::
   :header-rows: 1
   :widths: 35 15 60

   * - Class
     - Methods
     - Headers
   * - ``Administration`` (``amc``)
     - 14
     - ``Amazon-Advertising-API-AdvertiserId``,
       ``Amazon-Advertising-API-MarketplaceId``
   * - ``Reporting`` (``amc``)
     - 17
     - ``Amazon-Advertising-API-AdvertiserId``,
       ``Amazon-Advertising-API-MarketplaceId``
   * - ``RuleBasedAudiences`` (``amc``)
     - 6
     - ``Amazon-Advertising-API-EntityId``,
       ``Amazon-Marketing-Cloud-Audience-InstanceId``
   * - ``MediaPlan``
     - 41
     - ``editToken``
   * - ``Audiences``
     - 2
     - ``AdvertiserId`` (also listed in Spelling variants above)

How routes are marked
~~~~~~~~~~~~~~~~~~~~~

In Sponsored Products, Sponsored Brands and Sponsored Display, Amazon
ignores extra identity headers as long as ``Amazon-Advertising-API-Scope``
is present. Marking each route with exactly the headers its contract
declares is therefore not a fix for today; it is correctness for the day
Amazon stops ignoring them, and it keeps ``account_id`` routes from
silently narrowing to one marketplace.

Which routes carry which mark is not listed here. That inventory changes
with the code, so it is kept by the coverage test in the repository, which
checks every route's mark against its contract. This page only records
what does not change.

v1
--

Marking status by group
~~~~~~~~~~~~~~~~~~~~~~~

51 v1 classes, 108 methods. Every method is in exactly one
group below, by the identity mark in its decorator, checked
against its All Ad Products contract. ``Recommendations``
appears in three groups, one per method.

.. list-table::
   :header-rows: 1
   :widths: 60 20 20

   * - Group
     - Methods
     - Status
   * - No identity header (``headers=[]``)
     - 11
     - Closed
   * - Scope only
     - 4
     - Closed
   * - AccountId only
     - 22
     - Partially tested
   * - Scope + AccountId
     - 48
     - Partially tested
   * - AccountId + Manager
     - 23
     - Partially tested
   * - Total
     - 108
     - In progress

15 methods are in closed groups, 42 tested and 51 partially
tested. "Tested" is not "closed": the 429 answers below are
inconclusive, so that group does not close yet.

No identity header (``headers=[]``) (11)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Selector: none. No Scope, AccountId or Manager-Account
travels, even if the credentials carry them. Their contracts
declare only ``Amazon-Ads-ClientId`` as required.

Tested 2026-12-28: the account queries below answered 200
with a three-identifier account and with a Scope-only
account. ``Reports`` and ``Recommendations`` answered 400
on the body (``reportIds`` / ``accessRequestedAccounts``
required), not on the header.

- ``AdvertiserAccounts`` (3): ``query_advertiser_accounts``,
  ``create_advertiser_accounts``,
  ``update_advertiser_accounts``
- ``ManagerAccounts`` (3): ``query_manager_accounts``,
  ``create_manager_accounts``, ``update_manager_accounts``
- ``SellingAccounts`` (1): ``query_selling_accounts``
- ``Reports`` (3): ``create_report``, ``retrieve_report``,
  ``delete_report``
- ``Recommendations`` (1): ``query_recommendations`` (query
  only; its other two methods are in the groups below)

Scope only (4)
~~~~~~~~~~~~~~

Selector: none. Only ``Amazon-Advertising-API-Scope``
travels; no AccountId or Manager-Account, even if the
credentials carry them. The contracts declare Scope as
required, with no other identity header.

Tested 2026-12-28: the Brand Store probe answered 404
because the invented ``storeId`` does not exist, a business
response and not an identity-header rejection, so the
Scope-only mark reaches Amazon's business logic.

- ``BrandStoreEditionPublishVersions`` (2):
  ``query_brand_store_edition_publish_versions``,
  ``update_brand_store_edition_publish_versions``
- ``BrandStoreEditions`` (1): ``list_brand_store_editions``
- ``BrandStorePages`` (1): ``query_brand_store_pages``

AccountId only (22) -- partially tested
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Selector: none. Only ``Amazon-Ads-AccountId`` travels, so
the credentials must carry ``account_id``; a Scope-only
account cannot call these.

Partially tested 2026-12-28: ``LocationIndexes``
answered 200 with the three-identifier account (and 401
with the Scope-only one, which cannot call this group).
``AdAssociations``, ``Labels`` and
``LabelObjectAssociations`` queries answered 401 with both
accounts: a permissions answer, not evidence against the
AccountId-only mark, but no 200 yet either.
``CampaignForecasts`` answered a business error for an
invented ``campaignId``, so its mark reaches Amazon's
business logic. ``DealAdvertiserAccessEntries`` and
``DealAdvertiserAccesses`` answered 401, a permissions
answer like the ones above. No group test
is recorded yet for ``GeoLocations`` create,
``Recommendations`` list or ``SupplierTargetItems``, so the
group stays partially tested, not closed.

Note: ``GeoLocations``, ``LocationIndexes`` and
``Recommendations`` list also declare
``Amazon-Ads-Manager-AccountId`` as optional; they are
marked AccountId only.

- ``CampaignForecasts`` (1):
  ``retrieve_dsp_campaign_forecasts``
- ``DealAdvertiserAccessEntries`` (3):
  ``create_deal_advertiser_access_entries``,
  ``delete_deal_advertiser_access_entries``,
  ``query_deal_advertiser_access_entries``
- ``DealAdvertiserAccesses`` (3):
  ``create_deal_advertiser_accesses``,
  ``delete_deal_advertiser_accesses``,
  ``retrieve_deal_advertiser_accesses``
- ``DealPreferences`` (2): ``create_deal_preferences``,
  ``list_deal_preferences``
- ``AdAssociations`` (4): ``query_ad_associations``,
  ``create_ad_associations``, ``update_ad_associations``,
  ``delete_ad_associations``
- ``GeoLocations`` (1): ``create_geo_locations``
- ``LabelObjectAssociations`` (1):
  ``query_label_object_associations``
- ``Labels`` (1): ``query_labels``
- ``LocationIndexes`` (4): ``create_location_index``,
  ``list_location_indexes``, ``retrieve_location_indexes``,
  ``update_location_indexes``
- ``Recommendations`` (1): ``list_recommendations`` (list
  only; its other two methods are in the groups above and
  below)
- ``SupplierTargetItems`` (1):
  ``query_supplier_target_items``

Scope + AccountId (48) -- partially tested, selector decides
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Selector: yes, if the credentials carry both ``profile_id``
and ``account_id``. Pick ``selector='profile_id'`` for one
marketplace or ``selector='account_id'`` for all
marketplaces, exactly as in Billing. With only one of them,
that one travels and no selector is needed. The contracts
declare both, AccountId optional and Scope optional, with
ClientId required, except ``AdvertisingDeals``,
``CommitmentSpends``, ``Commitments`` and
``StreamSubscriptions`` (see below).

Tested 2026-12-28 with an account carrying profile,
account and manager identifiers, running each query
twice, once with ``selector='profile_id'`` (Scope) and once
with ``selector='account_id'`` (AccountId):

- Scope selector, 200: ``AdExtensions``, ``AdGroups``,
  ``Ads``, ``BrandStores``, ``Campaigns``,
  ``RecommendationTypes`` and ``Targets``.
- AccountId selector, 400 "Multi marketplace query requests
  only support query by primary resource id": ``AdGroups``,
  ``Ads``, ``Campaigns`` and ``Targets``. The selector
  reaches the client and AccountId travels; Amazon rejects
  the multi-marketplace query.
- ``BrandStores``: 200 with Scope, 400 with AccountId
  because a profile is required.
- ``RecommendationTypes``: 200 with both selectors.
- ``AdvertisingDealTargets``: 400, invalid ``dealId``, with
  both selectors (invented id): a business answer either
  way, so the selector reaches the client.
- ``BrandedKeywordsPricings``: 400 validation with both
  selectors: a body answer either way, not an
  identity-header rejection.
- ``CommitmentSpends``: 404 business response with Scope,
  400 profile required with AccountId (see below).
- ``Commitments``: 200 with Scope, 400 profile required
  with AccountId (see below).
- Inconclusive, 429 rate limit: ``Portfolios`` with both
  selectors, and ``AdExtensions`` with the AccountId
  selector (200 with Scope). These say nothing about the
  mark and have to be re-run.
- No group test yet for ``KeywordReservationValidations``,
  ``ReservedTargetPricings`` or ``StreamSubscriptions``, and
  no successful group test yet for the ``Recommendations``
  SB create. ``AdvertisingDeals`` and ``StreamSubscriptions``
  differ from their contracts (see below). Until the 429
  cases re-run clean and the new classes are tested, this
  group is partially tested, not closed.

- ``AdExtensions`` (3): ``query_ad_extensions``,
  ``create_ad_extensions``, ``update_ad_extensions``
- ``AdGroups`` (4): ``query_ad_groups``,
  ``create_ad_groups``, ``update_ad_groups``,
  ``delete_ad_groups``
- ``Ads`` (4): ``query_ads``, ``create_ads``,
  ``update_ads``, ``delete_ads``
- ``AdvertisingDealTargets`` (3):
  ``query_advertising_deal_targets``,
  ``create_advertising_deal_targets``,
  ``delete_advertising_deal_targets``
- ``AdvertisingDeals`` (7): ``query_advertising_deals``,
  ``create_advertising_deals``,
  ``update_advertising_deals``,
  ``query_sb_advertising_deals``,
  ``create_sb_advertising_deals``,
  ``update_sb_advertising_deals``,
  ``delete_sb_advertising_deals``
- ``BrandStores`` (1): ``query_brand_stores``
- ``BrandedKeywordsPricings`` (1):
  ``create_sb_branded_keywords_pricings``
- ``Campaigns`` (4): ``query_campaigns``,
  ``create_campaigns``, ``update_campaigns``,
  ``delete_campaigns``
- ``CommitmentSpends`` (1): ``retrieve_commitment_spends``
- ``Commitments`` (5): ``list_commitments``,
  ``create_commitments``, ``query_commitments``,
  ``retrieve_commitments``, ``update_commitments``
- ``Portfolios`` (3): ``create_portfolios``,
  ``query_portfolios``, ``update_portfolios``
- ``RecommendationTypes`` (1):
  ``query_sb_recommendation_types``
- ``Recommendations`` (1): ``create_recommendations_sb``
  (SB create only; its other two methods are in the groups
  above)
- ``Targets`` (4): ``query_targets``, ``create_targets``,
  ``update_targets``, ``delete_targets``
- ``KeywordReservationValidations`` (1):
  ``create_keyword_reservation_validations``
- ``ReservedTargetPricings`` (1):
  ``create_reserved_target_pricings``
- ``StreamSubscriptions`` (4):
  ``create_stream_subscriptions``,
  ``delete_stream_subscriptions``,
  ``query_stream_subscriptions``,
  ``retrieve_stream_subscriptions``

AccountId + Manager (23) -- partially tested
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Selector: yes, if the credentials carry both ``account_id``
and ``manager_account_id``. Pick ``selector='account_id'`` or
``selector='manager_account_id'``; with only one of them, that
one travels and no selector is needed. The contracts declare
``Amazon-Ads-AccountId`` and the manager variant
``Amazon-Ads-Manager-AccountId``, both optional, with
ClientId required; the mark uses the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends.

Partially tested 2026-12-28 with both selectors: 401 either
way, a permissions answer, not evidence against the mark, but
no 200 yet either. No group test is recorded yet for the
supplier and publisher classes below, so the group stays
partially tested, not closed.

- ``BuyerSeats`` (2): ``list_buyer_seats``,
  ``create_buyer_seats``
- ``DealAvailses`` (1): ``query_deal_availses``
- ``DealPerformances`` (1): ``query_deal_performances``
- ``DealPlanningMetricses`` (1):
  ``query_deal_planning_metricses``
- ``Events`` (1): ``create_events``
- ``Publishers`` (1): ``query_publishers``
- ``Sellers`` (1): ``query_sellers``
- ``SupplierAdProductPrices`` (1):
  ``create_supplier_ad_product_prices``
- ``SupplierAdProducts`` (1):
  ``query_supplier_ad_products``
- ``SupplierProposalDestinations`` (1):
  ``query_supplier_proposal_destinations``
- ``SupplierProposals`` (3): ``create_supplier_proposals``,
  ``query_supplier_proposals``, ``update_supplier_proposals``
- ``SupplierProposedDealForecasts`` (1):
  ``create_supplier_proposed_deal_forecasts``
- ``SupplierProposedDealHistoricalVersions`` (1):
  ``query_supplier_proposed_deal_historical_versions``
- ``SupplierProposedDealRevisions`` (2):
  ``create_supplier_proposed_deal_revisions``,
  ``update_supplier_proposed_deal_revisions``
- ``SupplierProposedDeals`` (3):
  ``create_supplier_proposed_deals``,
  ``query_supplier_proposed_deals``,
  ``update_supplier_proposed_deals``
- ``SupplierPublishers`` (1):
  ``query_supplier_publishers``
- ``Suppliers`` (1): ``query_suppliers``

Behaviour that differs from the contract
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A few routes behave differently from what their contract
declares. The tested behaviour is recorded with its date, so
the working identity can be picked with ``selector=``. If
Amazon changes the behaviour without changing the contract,
nothing detects it until a call fails, and the date says how
old the evidence is.

- ``AdvertisingDeals`` (7 methods), tested 2026-12-28. The
  contract declares ``Amazon-Ads-AccountId`` required on the
  generic routes and optional on ``/sb``,
  ``Amazon-Ads-ClientId`` required, and Scope optional on
  ``/sb``; all 7 are marked AccountId + Scope, as declared.
  With AccountId travelling Amazon answered 400, "Unable to
  parse advertiserId from gateway header"; with Scope alone
  it answered 200. Use ``selector='profile_id'``.

- ``CommitmentSpends`` (1 method), tested 2026-12-28. The
  contract declares only ``Amazon-Ads-ClientId`` as
  required, with no identity header, but in practice the
  route asks for a profile, so it is marked Scope +
  AccountId. With Scope it answered 404, a business
  response; with AccountId it answered 400, profile
  required. Use ``selector='profile_id'``.

- ``Commitments`` (5 methods), tested 2026-12-28. The
  contract declares only ``Amazon-Ads-ClientId`` as
  required, with no identity header except on create,
  which also declares the manager variant
  ``Amazon-Ads-Manager-AccountId`` and Scope as optional,
  but in practice the routes ask for a profile, so they
  are marked Scope + AccountId. With Scope it answered
  200; with AccountId it answered 400, profile required.
  Use ``selector='profile_id'``.

- ``StreamSubscriptions`` (4 methods), not yet tested. The
  contract declares only ``Amazon-Ads-ClientId`` as
  required, with no identity header, but the routes are
  marked Scope + AccountId; ``selector=`` picks which
  identifier travels.
