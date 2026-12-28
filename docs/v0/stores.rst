Stores
======

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reference/2/stores
    * - **Class**
      - not implemented

.. admonition:: Note
   :class: note

   Testing the ``GET /v2/stores`` endpoint against Amazon's API returns ``404 Method Not Found``.
   This page is kept to replicate the vendor documentation structure.

Stores operations (v2).

.. _stores-list-stores:

listStores
----------

GET /v2/stores -- List stores

.. code-block:: http

   GET /v2/stores HTTP/1.1
   Host: advertising-api.amazon.com
   Authorization: Bearer <access_token>
   Amazon-Advertising-API-ClientId: <client_id>
   Amazon-Advertising-API-Scope: <profile_id>

**Response: 404 Not Found**

.. code-block:: json

   {
     "code": "NOT_FOUND",
     "details": "Method Not Found",
     "requestId": "J6M9B7KPF4QNA4H203R1"
   }

**Note:** The vendor documents this endpoint for listing stores (names, brand entity IDs, page URLs) used in Sponsored Brands campaigns. In real testing, the endpoint returns 404.