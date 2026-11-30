Audiences
=========

.. autoclass:: ad_api.api.AdsDataManager
    :noindex:
    :members: list_audience_datasets, create_audience_dataset,
              get_audience_dataset, ingest_audiences

.. note::

    ``create_audience_dataset`` only creates the shell: the DataSet exists
    with its schema and no members. Members go in through
    ``ingest_audiences``, which uses the vendor media type
    ``application/vnd.admAudiences.v1+json`` for the request and the
    response, so that endpoint declares its own ``Content-Type`` and
    ``Accept``.

.. code-block:: python

    from ad_api.api import AdsDataManager

    adm = AdsDataManager()

    data_set = adm.create_audience_dataset(body={
        'name': 'prospects-q4',
        'countryCode': 'ES',
    })

    adm.ingest_audiences(data_set.payload['dataSetId'], body={
        'members': [{
            'action': 'CREATE',          # or DELETE, in the same request
            'externalUserId': '...',
            'userIdentity': {...},
        }],
    })
