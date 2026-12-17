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

The vendor organizes this family into three sections:

.. list-table::
    :header-rows: 1
    :widths: 30 70

    * - Section
      - Description
    * - `AMC Accounts <amc_accounts.html>`_
      - List AMC accounts linked to your developer account
    * - `Collaboration Instance Management <collaboration_instance_management.html>`_
      - Manage AWS Clean Rooms collaborations, ID mapping tables, jobs, and namespaces
    * - `Instance Management <instance_management.html>`_
      - Create, update, delete instances; manage advertisers and AWS account metadata

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    administration/amc_accounts
    administration/collaboration_instance_management
    administration/instance_management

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