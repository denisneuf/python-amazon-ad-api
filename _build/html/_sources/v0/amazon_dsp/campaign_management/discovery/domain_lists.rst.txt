Domain lists
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-domain-lists
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-DomainLists-V1_prod_3p.json

The domain lists a campaign can target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    domain_lists/list_domain_lists

.. autoclass:: ad_api.api.dsp.DspDiscoveryDomainLists
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/domainLists/list``
         - ``list_domain_lists``
         - ``200``

    ### Notes

    Plain ``application/json``.

    ``ClientId`` and ``Scope`` required; ``AccountId`` optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryDomainLists

        client = DspDiscoveryDomainLists(account='my_account', debug=False)

        res = client.list_domain_lists(...)
