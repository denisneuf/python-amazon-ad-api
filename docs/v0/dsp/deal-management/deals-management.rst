Deals Management
================

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-create-update-deals <https://advertising.amazon.com/API/docs/en-us/dsp-create-update-deals>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiDeals_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiDeals_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.deals_management.DspDealsManagement``

.. autoclass:: ad_api.api.dsp.deals_management.DspDealsManagement
   :noindex:
   :no-members:

Esta página agrupa los endpoints para crear y actualizar deals de terceros.

.. _dsp-deals-create-deal:

create_deal
-----------

POST /dsp/inventory/deals -- CreateDeal

Creates a third party deal object matching the submitted parameters.

.. automethod:: ad_api.api.dsp.deals_management.DspDealsManagement.create_deal
   :noindex:

.. _dsp-deals-update-deal:

update_deal
-----------

PUT /dsp/inventory/deals/{dealId} -- UpdateDeal

Updates a third party deal object matching the submitted parameters.

.. automethod:: ad_api.api.dsp.deals_management.DspDealsManagement.update_deal
   :noindex: