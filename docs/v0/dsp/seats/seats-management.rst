.. rst-class:: hide-me

Seats
======

.. rubric:: DSP Seats
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-seats
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GSeatsApiService_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GSeatsApiService_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.seats_management.DspSeatsManagement``

.. autoclass:: ad_api.api.dsp.seats_management.DspSeatsManagement
   :noindex:
   :no-members:

.. _dsp-seats-create-seat:

Create Seat
-----------

.. _dsp-seats-create-advertiser-seat:

create_advertiser_seat
~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/seats/advertisers/create -- CreateAdvertiserSeats

Creates a seat for an advertiser. Returns **202 accepted** (async creation).

.. automethod:: ad_api.api.dsp.seats_management.DspSeatsManagement.create_advertiser_seat
   :noindex:

.. _dsp-seats-current-seat:

Current Seat
------------

.. _dsp-seats-list-current-advertiser-seats:

list_current_advertiser_seats
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/seats/advertisers/current/list -- ListAdvertiserSeats

Lists the seats the caller holds right now. Read only, POST because the filter goes in the body.

.. automethod:: ad_api.api.dsp.seats_management.DspSeatsManagement.list_current_advertiser_seats
   :noindex:

.. _dsp-seats-reconcile-seat:

Reconcile Seat
--------------

.. _dsp-seats-reconcile-seats:

reconcile_seats
~~~~~~~~~~~~~~~

POST /v1/seats/reconcile -- ReconcileAdvertiserSeat

Reconciles the seats of the caller. Note: this route has no ``/dsp`` prefix and declares no parameters at all in the contract.

.. automethod:: ad_api.api.dsp.seats_management.DspSeatsManagement.reconcile_seats
   :noindex: