Data rooms
==========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Class**
      - :class:`AdsDataManager`
    * - **Methods**
      - ``get_dataroom(**kwargs)``, ``create_dataroom(**kwargs)``,
        ``get_dataroom_metadata(**kwargs)``
    * - **Routes**
      - ``GET /adm/datarooms``, ``POST /adm/datarooms``,
        ``GET /adm/datarooms/metadata``

A Data room is where the account's first-party data lands: one per advertiser,
with the region the service assigns. ``create_dataroom`` sends no body, and
``get_dataroom`` answers 404 while the room does not exist yet.

``get_dataroom_metadata`` is a summary, not the room itself: it counts the
DataSets, the destinations and the linked accounts.

.. code-block:: python

    from ad_api.api import AdsDataManager

    adm = AdsDataManager()                       # reads credentials.yml
    room = adm.get_dataroom()
    meta = adm.get_dataroom_metadata().payload   # {'totalDataSets': 0, ...}
