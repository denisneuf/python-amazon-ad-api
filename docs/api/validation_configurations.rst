Validation configurations
=========================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/validation-configuration
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ValidationConfigurationsAPI_prod_3p.json

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    validation_configurations/retrieve_validation_campaigns
    validation_configurations/retrieve_validation_targeting_clauses

.. autoclass:: ad_api.api.ValidationConfigurations
    :noindex:

    ### Example python

    .. code-block:: python

        from ad_api.api import ValidationConfigurations

        dictionary = \
        {
            "countryCodesList": [
                "ES"
            ],
            "entityTypesList": [
                "SELLER"
            ],
            "programTypesList": [
                "SB"
            ]
        }

        result = ValidationConfigurations().retrieve_validation_campaigns(
            body=dictionary
        )
        payload = result.payload

    ### Example python

    .. code-block:: python

        from ad_api.api import ValidationConfigurations

        dictionary = \
        {
            "countryCodesList": [
                "ES"
            ],
            "entityTypesList": [
                "VENDOR"
            ],
            "programTypesList": [
                "SP"
            ]
        }

        result = ValidationConfigurations().retrieve_validation_targeting_clauses(
            body=dictionary
        )
        payload = result.payload
