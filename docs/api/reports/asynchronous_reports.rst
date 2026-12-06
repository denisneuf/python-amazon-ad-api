Asynchronous Reports
====================

The three operations of the Asynchronous Reports tag:

Creates a report request
------------------------

Creates an asynchronous report request. Returns a reportId to poll.

.. automethod:: ad_api.api.Reports.post_report
    :no-index:

Gets a generation status of report by id
----------------------------------------

Polls the report generation status. When status reaches COMPLETED, the response includes a download URL.

.. automethod:: ad_api.api.Reports.get_report
    :no-index:

Deletes a report by id
----------------------

Cancels a report that is still in PENDING status.

.. automethod:: ad_api.api.Reports.delete_report
    :no-index: