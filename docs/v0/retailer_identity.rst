Retailer Identity API for Retail Ad Service
===========================================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/retail-ad-service/retailer-identity
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/RetailerIdentityAPIforRetailAdService_prod_3p.json


The retailers an advertiser can target in Retail Ad Service campaign
management. Section *Retailer identity* of the vendor tree, under
:doc:`Retail Ad Service <retail_ad_service>`.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    retailer_identity/list_retailers

.. autoclass:: ad_api.api.RasRetailerIdentity
    :noindex:

    .. note::

        One route, read only: POST /ras/v1/retailers/list. The body is optional
        and every member is a filter; no body answers the default page.
        maxResults goes up to 200.

    ### Example

    .. code-block:: python

        from ad_api.api import RasRetailerIdentity

        retailers = RasRetailerIdentity(account='default').list_retailers(
            body={'countryCodeFilter': {'include': ['US']}, 'maxResults': 200}
        )
        for retailer in retailers.payload['retailers']:
            print(retailer['retailerId'], retailer['name'], retailer['status'])
