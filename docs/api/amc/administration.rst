AMC Administration
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/administration
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCAdministration_prod_3p.json


The AMC Administration API allows managing AMC accounts and instances.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    administration/list_accounts

.. autoclass:: ad_api.api.amc.Administration
    :noindex:

    ### Example listing AMC accounts

    .. code-block:: python

        import logging
        from ad_api.api.amc import Administration

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def list_accounts():

            try:

                result = Administration(debug=True).list_accounts()

                logging.info(result)

            except Exception as error:
                logging.info(error)

        if __name__ == '__main__':

            list_accounts()