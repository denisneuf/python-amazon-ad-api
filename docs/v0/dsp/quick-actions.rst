.. rst-class:: hide-me

Quick actions
=============

.. rubric:: DSP Quick Actions
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-quick-actions
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPQuickActions_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPQuickActions_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.quick_actions.DspQuickActions``

.. autoclass:: ad_api.api.dsp.quick_actions.DspQuickActions
   :noindex:
   :no-members:

.. _dsp-quick-actions-batch-create:

batch_create_executions
-----------------------

POST /dsp/v1/quickactions/batchCreateExecutions -- batchCreateExecutionsV1

Creates executions in bulk. Returns **207** multi-status (one per execution). Requires ``advertiserId`` and ``marketplaceId``.

.. automethod:: ad_api.api.dsp.quick_actions.DspQuickActions.batch_create_executions
   :noindex:

.. _dsp-quick-actions-batch-get:

batch_get_executions
--------------------

POST /dsp/v1/quickactions/batchGetExecutions -- batchGetExecutionsV1

Reads executions in bulk. Returns **207** multi-status. Requires ``advertiserId`` and ``marketplaceId``.

.. automethod:: ad_api.api.dsp.quick_actions.DspQuickActions.batch_get_executions
   :noindex:

.. _dsp-quick-actions-create:

create_execution
----------------

POST /dsp/v1/quickactions/{actionId}/executions -- createExecutionV1

Executes one quick action. Returns **201 created**. Requires ``advertiserId`` and ``marketplaceId``.

.. automethod:: ad_api.api.dsp.quick_actions.DspQuickActions.create_execution
   :noindex:

.. _dsp-quick-actions-get:

get_execution
-------------

GET /dsp/v1/quickactions/{actionId}/executions/{executionId} -- getExecutionV1

Reads one execution. Returns ``200``. Requires ``advertiserId`` and ``marketplaceId``.

.. automethod:: ad_api.api.dsp.quick_actions.DspQuickActions.get_execution
   :noindex:

.. _dsp-quick-actions-start:

start_execution
---------------

PUT /dsp/v1/quickactions/{actionId}/executions/{executionId}/start -- startExecutionV1

Starts an execution created in preview mode. Returns ``200``. Requires ``advertiserId`` and ``marketplaceId``.

.. automethod:: ad_api.api.dsp.quick_actions.DspQuickActions.start_execution
   :noindex: