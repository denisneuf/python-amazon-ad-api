Brand Home
==========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - not indexed by Amazon; the vendor page has not been found yet
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BrandHome_prod_3p.json


Brand store listing and the pages inside a store. Two routes, both POST and
both read only.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    brand_home/list_stores
    brand_home/list_store_pages

.. autoclass:: ad_api.api.BrandHome
    :noindex:

    .. note::

        The contract declares no servers, no security and no identity header,
        so what the service accepts was measured: identity is
        Amazon-Advertising-API-Scope only; each route takes the media type it
        declares (its BNF twin also works) and refuses application/json with
        400 Cannot consume content type; identifierType is ENTITY_ID on stores
        and STORE on pages; identifier must equal the entity id the service
        derives from the headers, and pages take the storeId that list_stores
        returns.

    .. warning::

        Needs amazon_stores_view or another of the permissions the route
        description names. A profile without it answers 401.

    ### Example, stores then their pages

    .. code-block:: python

        from ad_api.api import BrandHome

        bh = BrandHome(account='default')

        # the advertiser entity, as the service derives it from the headers
        stores = bh.list_stores(body={
            'identifier': '<entity id>',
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
