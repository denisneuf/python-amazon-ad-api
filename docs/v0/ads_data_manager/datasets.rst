Datasets
========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Class**
      - :class:`AdsDataManager`
    * - **Methods**
      - ``list_dataset_details(**kwargs)``,
        ``delete_dataset(dataSetId, **kwargs)``,
        ``get_dataset_metrics(dataSetId, **kwargs)``,
        ``get_dataset_aggregates(dataSetId, **kwargs)``
    * - **Routes**
      - ``POST /adm/datasets/list``, ``DELETE /adm/datasets/{dataSetId}``,
        ``GET /adm/datasets/{dataSetId}/metrics``,
        ``POST /adm/datasets/{dataSetId}/metrics/aggregates``

``list_dataset_details`` and ``get_dataset_aggregates`` are ``POST``
because they take a filter, not because they write. They use the vendor media
type ``application/vnd.admmetrics.v1+json`` for both the request and the
response, so the endpoint declares its own ``Content-Type`` and
``Accept``.

``delete_dataset`` drops the DataSet and the data in it. Nothing calls it.

.. code-block:: python

    adm = AdsDataManager()

    adm.list_dataset_details(body={'datasetIds': ['...']})
    adm.get_dataset_metrics('<dataSetId>')
    adm.get_dataset_aggregates('<dataSetId>', body={
        'startDate': '2026-11-01',
        'endDate': '2026-11-30',
        'metrics': ['VALID'],
    })

The aggregate ``metrics`` values are ``CONSENTED``, ``RECEIVED``,
``RESOLVED`` and ``VALID``.
