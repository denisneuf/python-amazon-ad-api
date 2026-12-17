Quick actions
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-quick-actions
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPQuickActions_prod_3p.json

Executing a quick action on demand, in bulk or one at a time.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    quick_actions/batch_create_executions
    quick_actions/batch_get_executions
    quick_actions/create_execution
    quick_actions/get_execution
    quick_actions/start_execution

.. autoclass:: ad_api.api.dsp.DspQuickActions
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/quickactions/batchCreateExecutions``
         - ``batch_create_executions``
         - ``207``
       * - ``POST /dsp/v1/quickactions/batchGetExecutions``
         - ``batch_get_executions``
         - ``207``
       * - ``POST /dsp/v1/quickactions/{actionId}/executions``
         - ``create_execution``
         - ``201``
       * - ``GET /dsp/v1/quickactions/{actionId}/executions/{executionId}``
         - ``get_execution``
         - ``200``
       * - ``PUT /dsp/v1/quickactions/{actionId}/executions/{executionId}/start``
         - ``start_execution``
         - ``200``

    ### Two headers nobody else uses

    Every route here requires **``Amazon-Advertising-API-AdvertiserId``** and
    **``Amazon-Advertising-API-MarketplaceId``**. No other DSP family takes them,
    so they are not in the identity header set the decorator knows: the methods
    set them from ``advertiserId=`` and ``marketplaceId=``, and raise when either
    is missing, because the service will reject the call anyway.

    ``ClientId`` is required too; ``Amazon-Ads-AccountId`` is optional.

    ### The request carries v1.0, the answer v1

    The two batch routes go in as ``vnd.dspbatchcreateexecutionsrequest.v1.0`` and
    come back as ``vnd.dspbatchcreateexecutionsresponse.v1``. The single
    executions use ``vnd.dspexecution.v1`` on both sides.

    ### Example

    .. code-block:: python

        from ad_api.api import DspQuickActions

        client = DspQuickActions(account='my_account', debug=False)

        client.create_execution('<actionId>', advertiserId='<advertiserId>',
                                marketplaceId='ATVPDKIKX0DER', preview='true')
