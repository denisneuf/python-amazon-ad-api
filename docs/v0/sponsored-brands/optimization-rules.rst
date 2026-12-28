Optimization rules
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod#tag/OptimizationRules
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json
    * - **Class**
      - ``ad_api.api.sb.optimization_rules.OptimizationRules``

.. autoclass:: ad_api.api.sb.optimization_rules.OptimizationRules
   :noindex:
   :no-members:

The optimization recommendation is documented on the Recommendations page.

.. _v4-create-optimization-rules:

create_optimization_rules
-------------------------

POST /sb/rules/optimization -- CreateSponsoredBrandsOptimizationRules

Creates optimization rules.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.create_optimization_rules
   :noindex:

.. _v4-update-optimization-rules:

update_optimization_rules
-------------------------

PUT /sb/rules/optimization -- UpdateSponsoredBrandsOptimizationRules

Updates optimization rules.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.update_optimization_rules
   :noindex:

.. _v4-associate-optimization-rules:

associate_optimization_rules
----------------------------

POST /sb/rules/optimization/associate -- AssociateSponsoredBrandsOptimizationRules

Associates optimization rules.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.associate_optimization_rules
   :noindex:

.. _v4-list-optimization-rules:

list_optimization_rules
-----------------------

POST /sb/rules/optimization/list -- ListSponsoredBrandsOptimizationRules

Returns a list of optimization rules.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.list_optimization_rules
   :noindex:

.. _v4-disassociate-optimization-rules:

disassociate_optimization_rules
-------------------------------

POST /sb/rules/optimization/disassociate -- DisassociateSponsoredBrandsOptimizationRules

Disassociates optimization rules.

.. automethod:: ad_api.api.sb.optimization_rules.OptimizationRules.disassociate_optimization_rules
   :noindex:
