Frequency groups
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupV1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupV1_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.frequency_groups.DspFrequencyGroups``

Frequency groups operations.

.. autoclass:: ad_api.api.dsp.frequency_groups.DspFrequencyGroups
   :noindex:
   :no-members:

.. _dsp-frequency-groups-create-frequency-group:

create_frequency_group
----------------------

POST /frequencyGroups/v1 -- createFrequencyGroupV1

Creates a frequency group with basic details and generates a frequency group identifier.

.. automethod:: ad_api.api.dsp.frequency_groups.DspFrequencyGroups.create_frequency_group
   :noindex:

.. _dsp-frequency-groups-list-frequency-groups:

list_frequency_groups
---------------------

POST /frequencyGroups/v1/list -- listFrequencyGroupsV1

Gets a list of frequency groups for a given advertiser or entity.

.. automethod:: ad_api.api.dsp.frequency_groups.DspFrequencyGroups.list_frequency_groups
   :noindex:

.. _dsp-frequency-groups-get-frequency-group:

get_frequency_group
-------------------

GET /frequencyGroups/v1/{frequencyGroupId} -- getFrequencyGroupV1

Gets basic details for a frequency group given a frequency group identifier.

.. automethod:: ad_api.api.dsp.frequency_groups.DspFrequencyGroups.get_frequency_group
   :noindex:

.. _dsp-frequency-groups-update-frequency-group:

update_frequency_group
----------------------

PATCH /frequencyGroups/v1/{frequencyGroupId} -- patchFrequencyGroupV1

Updates a frequency group.

.. automethod:: ad_api.api.dsp.frequency_groups.DspFrequencyGroups.update_frequency_group
   :noindex:
