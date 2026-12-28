Validation configurations
=========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/validation-configuration
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ValidationConfigurationsAPI_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ValidationConfigurationsAPI_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.validation_configurations.ValidationConfigurations``

Retrieves campaign validation configuration values per marketplace, entity
type, and program type.

.. autoclass:: ad_api.api.validation_configurations.ValidationConfigurations
   :noindex:
   :no-members:

.. _validation-configuration-retrieve-validation-campaigns:

retrieve_validation_campaigns
-----------------------------

POST /validationConfigurations/campaigns -- getCampaignsValidationConfigs

Retrieves the campaign configuration values used for campaign validation.

.. automethod:: ad_api.api.validation_configurations.ValidationConfigurations.retrieve_validation_campaigns
   :noindex:

.. _validation-configuration-retrieve-validation-targeting-clauses:

retrieve_validation_targeting_clauses
-------------------------------------

POST /validationConfigurations/targetingClauses -- getTargetingClausesValidationConfigs

Retrieves the configuration values used in targeting clause validation.

.. automethod:: ad_api.api.validation_configurations.ValidationConfigurations.retrieve_validation_targeting_clauses
   :noindex:
