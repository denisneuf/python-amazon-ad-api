Product metadata
================
.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/product-metadata
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ProductSelector_prod_3p.json


The Amazon Product Selector API allows integrators to receive product metadata such as inventory status, price, eligibility status and product details for SKUS or ASINs in their Product Catalog in order to launch, manage or optimize Sponsored Product, Sponsored Brands or Sponsored Display advertising campaigns. The Product Selector API is available to Sellers, Vendors, and Authors.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    metadata/get_products_metadata

.. autoclass:: ad_api.api.Metadata
    :noindex:

    ### Example getting the metadata of a search string

    .. code-block:: python

        import logging
        from ad_api.api import Metadata
        from ad_api.base import AdvertisingApiException

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def get_products_metadata(data: (str, dict)):

            try:

                result = Metadata(debug=True).get_products_metadata(
                    body=data
                )

                logging.info(result)

                product_metadata_list = result.payload.get("ProductMetadataList")

                logging.info(len(product_metadata_list))

                for product_metadata in product_metadata_list:
                    logging.info(product_metadata)

            except AdvertisingApiException as error:
                logging.info(error)

        if __name__ == '__main__':

            search_dict = \
                {
                    'checkItemDetails': True,
                    'adType': 'SP',
                    'checkEligibility': True,
                    'searchStr': 'obd2',
                    'pageIndex': 1,
                    'pageSize': 20,
                    'sortBy': 'CREATED_DATE',
                    'locale': 'es_ES'
                }

            get_products_metadata(search_dict)
