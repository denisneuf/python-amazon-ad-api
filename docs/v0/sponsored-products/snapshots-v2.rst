Snapshots
=========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/2-0/openapi
    * - **Specification**
      - `https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-products/2-0/openapi.yaml <https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-products/2-0/openapi.yaml>`_
    * - **Class**
      - not implemented

.. _sp2-requestsnapshot:

request_snapshot
----------------

POST /v2/sp/{recordType}/snapshot -- requestSnapshot

.. _sp2-getsnapshotstatus:

get_snapshot_status
-------------------

GET /v2/sp/snapshots/{snapshotId} -- getSnapshotStatus

.. _sp2-downloadsnapshot:

download_snapshot
-----------------

GET /v2/sp/snapshots/{snapshotId}/download -- downloadSnapshot

.. warning::

   **DEPRECATED** - These endpoints are deprecated. Use Version 3 instead.