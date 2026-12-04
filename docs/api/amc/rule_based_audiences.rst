AMC Rule-Based Audiences
========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-rba
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Rule-BasedAudiences_prod_3p.json

The AMC Rule-Based Audiences API manages query-based audiences and creates lookalike audiences for AMC instances.

The vendor organizes this family into two sections:

.. list-table::
    :header-rows: 1
    :widths: 30 70

    * - Section
      - Description
    * - `Rule-based audience <rule_based_audiences/rule_based_audience.html>`_
      - List, create, get, update, and delete query-based audiences
    * - `Rule-based audience lookalike <rule_based_audiences/rule_based_audience_lookalike.html>`_
      - Create lookalike audiences from existing query-based audiences

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    rule_based_audiences/rule_based_audience
    rule_based_audiences/rule_based_audience_lookalike

.. autoclass:: ad_api.api.amc.RuleBasedAudiences
   :members: list_query_based_audiences, create_query_based_audience, get_query_based_audience, update_query_based_audience, delete_query_based_audience, create_lookalike_audience
   :member-order: bysource
   :noindex:

    ### Example listing query-based audiences

    .. code-block:: python

        import logging
        from ad_api.api.amc import RuleBasedAudiences

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def list_query_based_audiences():

            try:

                result = RuleBasedAudiences(debug=True).list_query_based_audiences(
                    amazon_advertising_api_entity_id="your-entity-id",
                    amazon_marketing_cloud_audience_instance_id="your-amc-instance-id"
                )

                logging.info(result)

            except Exception as error:
                logging.info(error)

        if __name__ == '__main__':

            list_query_based_audiences()