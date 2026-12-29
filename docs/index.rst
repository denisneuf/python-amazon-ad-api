Python Amazon Advertising API documentation
===========================================

A Python 3.9 or newer wrapper for the Amazon Advertising API, with an
easy-to-use interface over both API versions Amazon publishes:

* :doc:`v1` — the 51 entities of the Amazon Ads API v1, all implemented:
  51 of 51 entities and 108 of 108 operations.
* :doc:`v0` — the v0 families, following Amazon's own tree: 181 callable
  entries across 27 of 29 families. Stores and Posts are retired by Amazon
  and have no class.

.. toctree::
   :maxdepth: 1

   installation
   credentials
   usage
   v0
   v1
   disclaimer
   reporting-example

.. note::
   The Sponsored Brands 4.0 contract is covered end to end, including budget
   rules, optimization rules, targeting categories, migration and the
   collection creatives. The 3.0 campaigns and ad groups remain only as
   reference: Amazon answers ``403 Endpoint has been deprecated`` and points
   to 4.0.

.. note::
   Most per-product routes take a versioned media type and the service routes
   on it. Sending ``application/json`` where a versioned type is expected
   answers ``404 Could not find resource``, which reads like a missing route
   but is only the wrong media type.

Example
-------

Credentials come from ``credentials.yml`` (see :doc:`config`); leaving
``account`` empty uses the ``default`` account.

.. literalinclude:: example.py
   :language: python
