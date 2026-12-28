Amazon DSP advertisers
======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-advertiser
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/dsp/3-0/advertiser.yaml
    * - **Class**
      - ``ad_api.api.dsp.DspAdvertiser``

Retrieve information of DSP advertisers.

.. autoclass:: ad_api.api.dsp.DspAdvertiser
   :noindex:
   :no-members:

.. _dsp-advertiser-get-advertiser:

get_advertiser
--------------

GET /dsp/advertisers/{advertiserId}

Returns advertiser information based on given advertiser id.

.. automethod:: ad_api.api.dsp.DspAdvertiser.get_advertiser
   :noindex:

.. _dsp-advertiser-list-advertisers:

list_advertisers
----------------

GET /dsp/advertisers

Returns a list of advertisers with information which satisfy the filtering criteria.

.. automethod:: ad_api.api.dsp.DspAdvertiser.list_advertisers
   :noindex:
