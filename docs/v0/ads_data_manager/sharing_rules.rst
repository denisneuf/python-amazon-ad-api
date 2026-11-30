Sharing Rules
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Class**
      - :class:`AdsDataManager`
    * - **Methods**
      - ``create_sharing_rule(**kwargs)``,
        ``list_sharing_rules(**kwargs)``,
        ``revoke_sharing_rule(sharingRuleId, **kwargs)``
    * - **Routes**
      - ``POST /adm/sharingRules``, ``POST /adm/sharingRules/list``,
        ``PATCH /adm/sharingRules/{sharingRuleId}/revoke``

A sharing rule gives one DataSet to another account or to an application.

.. code-block:: python

    adm = AdsDataManager()

    rule = adm.create_sharing_rule(body={
        'application': 'AUDIENCE_HUB',
        'dataSetId': '...',
        'destinationAccountId': '...',
        'marketplaceId': '...',
        'metadata': {...},
    })

    adm.list_sharing_rules(body={'statuses': ['ACTIVE']})
    adm.revoke_sharing_rule(rule.payload['sharingRuleId'])

``application`` is one of ``AMAZON_MARKETING_CLOUD``,
``AUDIENCE_HUB``, ``DSP_AUDIENCES``, ``EVENTS_MANAGER``,
``GEO_LOCATIONS`` or ``PG_DEALS``. The status of a rule is ``ACTIVE``,
``PENDING``, ``SHADOW`` or one of the three ``REVOKED_BY_*`` values.
``revoke_sharing_rule`` is final.
