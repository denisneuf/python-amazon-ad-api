Identity Deletion
=================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Class**
      - :class:`AdsDataManager`
    * - **Methods**
      - ``delete_identities(**kwargs)``
    * - **Routes**
      - ``POST /adm/identities/delete``

Deletes the end-user identities an advertiser uploaded, one or many, so the
DataSets stop holding them. The body takes ``targetIdentities``, and each
entry is either an ``externalUserId`` or an ``identity`` object with
hashed PII.

There is no undo and the client never calls it on its own.

.. code-block:: python

    adm.delete_identities(body={
        'targetIdentities': [{'externalUserId': '...'}],
    })
