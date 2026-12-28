Rule-based audiences
====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-rba
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Rule-BasedAudiences_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Rule-BasedAudiences_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.amc.rule_based_audiences.RuleBasedAudiences``

Rule-based audiences operations.

.. autoclass:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences
   :noindex:
   :no-members:

.. _amc-rule-based-audiences-rule-based-audience:

Rule-based audience
-------------------

.. _amc-rule-based-audiences-list-query-based-audiences:

list_query_based_audiences
~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/audiences/query -- getAllQueryBasedAudiencesByInstanceId

Get all query based audiences execution metadata.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.list_query_based_audiences
   :noindex:

.. _amc-rule-based-audiences-create-query-based-audience:

create_query_based_audience
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/audiences/query -- createQueryBasedAudience

Creates query based audience execution metadata information.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.create_query_based_audience
   :noindex:

.. _amc-rule-based-audiences-delete-query-based-audience:

delete_query_based_audience
~~~~~~~~~~~~~~~~~~~~~~~~~~~

DELETE /amc/audiences/query/{audienceExecutionId} -- deleteQueryBasedAudienceByAudienceExecutionId

Delete the AMC audience for a given audienceExecutionId.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.delete_query_based_audience
   :noindex:

.. _amc-rule-based-audiences-get-query-based-audience:

get_query_based_audience
~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/audiences/query/{audienceExecutionId} -- getQueryBasedAudienceByAudienceExecutionId

Get query based audience execution metadata for a given audienceExecutionId.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.get_query_based_audience
   :noindex:

.. _amc-rule-based-audiences-update-query-based-audience:

update_query_based_audience
~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /amc/audiences/query/{audienceExecutionId} -- updateQueryBasedAudienceByAudienceExecutionId

Update query based audience execution metadata for a given audienceExecutionId.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.update_query_based_audience
   :noindex:

.. _amc-rule-based-audiences-rule-based-audience-lookalike:

Rule-based audience lookalike
-----------------------------

.. _amc-rule-based-audiences-create-lookalike-audience:

create_lookalike_audience
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/audiences/lookalike -- createLookalikeAudience

Creates lookalike audience execution metadata information.

.. automethod:: ad_api.api.amc.rule_based_audiences.RuleBasedAudiences.create_lookalike_audience
   :noindex: