Seats
=====

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-seats
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GSeatsApiService_prod_3p.json

Creating seats for advertisers, listing the current ones, and reconciling.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    seats/create_advertiser_seat
    seats/list_current_advertiser_seats
    seats/reconcile_seats

.. autoclass:: ad_api.api.dsp.DspSeatsManagement
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/seats/advertisers/create``
         - ``create_advertiser_seat``
         - ``202``
       * - ``POST /dsp/v1/seats/advertisers/current/list``
         - ``list_current_advertiser_seats``
         - ``200``
       * - ``POST /v1/seats/reconcile``
         - ``reconcile_seats``
         - ``200``

    ### Notes

    Plain ``application/json``, no version.

    **202 on the create**: the seat is accepted and created asynchronously, not
    in the request.

    ``reconcile_seats`` is the only route here with no ``/dsp`` in the path, and
    the contract declares **no headers and no parameters at all** for it.

    ### Example

    .. code-block:: python

        from ad_api.api import DspSeatsManagement

        client = DspSeatsManagement(account='my_account', debug=False)

        client.create_advertiser_seat(body={...})
        res = client.list_current_advertiser_seats(body={})
