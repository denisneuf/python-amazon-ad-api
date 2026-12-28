Product eligibility
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/eligibility-prod-3p
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Eligibility_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Eligibility_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.eligibility.Eligibility``

Checks the eligibility of products for a given campaign type.

.. autoclass:: ad_api.api.eligibility.Eligibility
   :noindex:
   :no-members:

.. _products-product-eligibility:

Product Eligibility
-------------------

.. _products-get-eligibility:

get_eligibility
~~~~~~~~~~~~~~~

POST /eligibility/product/list -- productEligibility

Gets advertising eligibility status for a list of products.

.. automethod:: ad_api.api.eligibility.Eligibility.get_eligibility
   :noindex:

.. _products-get-eligibility-assistant:

get_eligibility_assistant
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /eligibility/product/list

Helper over ``get_eligibility``: not a vendor operation, it builds the
request from ASIN and SKU lists.

.. automethod:: ad_api.api.eligibility.Eligibility.get_eligibility_assistant
   :noindex:

.. _products-program-eligibility:

Program Eligibility
-------------------

.. _products-get-program-eligibility:

get_program_eligibility
~~~~~~~~~~~~~~~~~~~~~~~

POST /eligibility/programs -- ProgramEligibility

Checks the advertiser's eligibility to ad programs.

.. automethod:: ad_api.api.eligibility.Eligibility.get_program_eligibility
   :noindex:
