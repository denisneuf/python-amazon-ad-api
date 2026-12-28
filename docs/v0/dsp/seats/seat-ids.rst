.. rst-class:: hide-me

Seat IDs
=========

.. rubric:: DSP Seat IDs
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-seat-ids
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SeatIDs_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SeatIDs_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.seats.DspSeats``

.. autoclass:: ad_api.api.dsp.seats.DspSeats
   :noindex:
   :no-members:

.. _dsp-seat-ids-list-current-seats:

list_current_seats
------------------

POST /dsp/seats/current/list -- listCurrentSeatIds

Lists the seats of the caller. Read only. Supports media type versions ``v1`` and ``v2`` via ``version`` parameter. Accepts ``Amazon-Ads-Manager-AccountId`` without ``Amazon-Ads-AccountId``.

.. automethod:: ad_api.api.dsp.seats.DspSeats.list_current_seats
   :noindex: