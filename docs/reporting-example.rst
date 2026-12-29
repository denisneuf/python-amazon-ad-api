Reporting example
=================

A complete, runnable Sponsored Products report: request it, wait for
Amazon to generate it, download it, decompress it and write it as CSV.
Credentials come from ``credentials.yml`` (see :doc:`config`); the
account needs a ``profile_id``, because reporting routes carry only the
profile header (see :doc:`credential-headers`).

.. literalinclude:: reporting_example.py
   :language: python

Three things in that script are where reporting usually bites:

* **Generation is slow.** Minutes, sometimes much longer. Poll the
  ``reportId`` you got; do not create the report again, a duplicate
  create answers ``425``.
* **While it generates, GET may answer 404** instead of a status. That
  is not a missing report: keep polling the same id until the status
  reads ``COMPLETED`` and the answer carries the download ``url``.
* **Polling can be throttled.** On ``429``, wait at least the
  ``Retry-After`` seconds Amazon sends.

An empty report (no rows) is a valid answer, not a failed call. The
columns available depend on ``reportTypeId``; the contract linked from
:doc:`v0/reporting` is the authority, and a wrong column name fails
with a ``400`` naming the accepted values.

.. admonition:: Want the full examples pack?

   This page covers one Sponsored Products report. A complete pack is
   being prepared — reporting for Sponsored Brands and Sponsored
   Display, AMC, billing across marketplaces, pagination, retries and
   pandas/CSV pipelines, as runnable scripts. If you would pay for
   that, say so in an issue on the GitHub repository: interest decides
   whether it gets built.
