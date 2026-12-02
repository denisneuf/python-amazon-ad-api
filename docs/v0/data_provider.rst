Data provider
=============

For data providers that bring their own audiences into Amazon Ads: the metadata
that describes an audience, the records inside it, and the hashed variant that
ships identifiers already scrambled.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - :doc:`Record management <../api/record_management>`
      - yes
    * - :doc:`Hashed records <../api/hashed_records>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Record management <../api/record_management>
    Hashed records <../api/hashed_records>

Neither family asks for a profile or an account header: they are called with the
client id and the token, and the advertiser each record belongs to travels in
the body. That is why their methods declare no identity header at all.
