Seat IDs
========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-seat-ids
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SeatIDs_prod_3p.json

The seats the caller holds.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    seat_list/list_current_seats

.. autoclass:: ad_api.api.dsp.DspSeats
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/seats/current/list``
         - ``list_current_seats``
         - ``200``

    ### Notes

    ``vnd.dspseats``, and two versions: ``v1`` and ``v2``.

    **``Amazon-Ads-Manager-AccountId``, not ``Amazon-Ads-AccountId``**: the
    manager replaces the account on this route.

    ### Example

    .. code-block:: python

        from ad_api.api import DspSeats

        client = DspSeats(account='my_account', debug=False)

        res = client.list_current_seats(body={})
