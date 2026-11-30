Brand Home
==========

Brand store listing and the pages inside a store. Two routes, both ``POST``,
both read only.

.. list-table::
    :header-rows: 1
    :widths: 34 26 16 24

    * - Route
      - Method
      - Module
      - ``Content-Type`` the contract declares
    * - ``/brand/stores/v1/stores/list``
      - ``BrandHome.list_stores``
      - ``ad_api/api/brand_home.py``
      - ``application/vnd.bhstoreslist.v1+json``
    * - ``/brand/stores/v1/storePages/list``
      - ``BrandHome.list_store_pages``
      - ``ad_api/api/brand_home.py``
      - ``application/vnd.bhstorepageslist.v1+json``

Contract: ``BrandHome_prod_3p.json``, *Brand Home* 3.0, 9 050 B.
Documentation: not indexed by Amazon; the vendor page has not been found yet.

What the two routes take
------------------------

.. list-table::
    :header-rows: 1
    :widths: 24 14 14 48

    * - Member
      - Stores
      - Pages
      - Meaning
    * - ``identifier``
      - **required**
      - **required**
      - advertiser entity id for stores; store id (or brand) for pages
    * - ``identifierType``
      - **required**
      - **required**
      - ``ASIN``, ``BRAND_AID_ID``, ``ENTITY_ID``, ``GCOR``, ``NODE``, ``STORE``
    * - ``maxResults``
      - optional
      - optional
      - 1..30, default 30
    * - ``nextToken``
      - optional
      - optional
      - pagination input token

The answer carries ``stores`` (or ``storePages``) plus ``nextToken``. Each
store has ``storeId``, ``storeName``, ``brandEntityId`` and ``storeStatus`
(``APPROVED``, ``CANCELED``, ``DRAFT``, ``LIVE``, ``PENDING``, ``REJECTED``,
``SCHEDULED``).

Not the v1 query
----------------

:class:`~ad_api.api.v1.BrandStores` (``/adsApi/v1/query/brandStores``) is a
different family: it is the v1 query, it demands a ``storeNameFilter``, and it
lives under ``/adsApi/v1/``. This page covers ``/brand/stores/v1/`` only.

Identity and media types
------------------------

Both routes answer 200; this is what the service accepts (measured 2026-11-30,
``leadtech_fr``, ``probe_brand_home_stores_list.py`` and
``probe_brand_home_store_pages_list.py``):

.. list-table::
    :header-rows: 1
    :widths: 30 26 44

    * - What is sent
      - Answer
      - What it means
    * - ``Amazon-Advertising-API-Scope``
      - 200
      - the only identity header both routes take
    * - ``Amazon-Advertising-AccountId``
      - 400 ``profile ID required``
      - Scope is still needed; on its own it is not enough
    * - ``Amazon-Advertising-GlobalAccountId``
      - 400, complains about entityType/entityId
      - parsed, but not the identity the routes want
    * - the media type of the contract
      - 200
      - accepted (its BNF twin too)
    * - ``application/json``
      - 400 ``Cannot consume content type``
      - rejected
    * - ``identifierType: BRAND_AID_ID``
      - 400 ``not supported``
      - only ``ENTITY_ID`` (stores) and ``STORE`` (pages)

Getting the advertiser entity id
--------------------------------

``stores/list`` wants the advertiser entity (``ENTITY3412Q8SIECJWW`` on
``leadtech_fr``), not the ``account_id`` of the credentials
(``amzn1.ads-account.g....``). The service derives it from the identity headers
and rejects any other value with ``Got entityId from identifier = X while
entityId derived from headers = Y``. The Y in that message is truncated at 17
characters, so send a wrong value once and read the next answer: the full id
comes out on the retry.

Pages take the ``storeId`` that ``list_stores`` returns, not the entity id.

Example
-------

.. code-block:: python

    from ad_api.api import BrandHome

    bh = BrandHome(account='leadtech_fr')

    # the advertiser entity, not the account_id of the credentials
    stores = bh.list_stores(body={
        'identifier': 'ENTITY3412Q8SIECJWW',
        'identifierType': 'ENTITY_ID',
    })
    for store in stores.payload['stores']:
        print(store['storeId'], store['storeName'], store['storeStatus'])

    pages = bh.list_store_pages(body={
        'identifier': stores.payload['stores'][0]['storeId'],
        'identifierType': 'STORE',
    })
    for page in pages.payload['storePages']:
        print(page['storePageName'], page['storePageUrl'], page['storePageStatus'])

That snippet is what produced the 200s in the table above.
