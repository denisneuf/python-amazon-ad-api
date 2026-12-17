Inherited settings
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-inherited-settings
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/InheritedSettingsAPI-V1_prod_3p.json

The settings an entity inherits from its parent when it does not set its own.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    inherited_settings/create_inherited_settings
    inherited_settings/delete_inherited_settings
    inherited_settings/list_inherited_settings
    inherited_settings/create_general_settings
    inherited_settings/delete_general_settings
    inherited_settings/list_general_settings

.. autoclass:: ad_api.api.dsp.DspInheritedSettings
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/inheritedSettings``
         - ``create_inherited_settings``
         - ``207``
       * - ``POST /dsp/v1/inheritedSettings/delete``
         - ``delete_inherited_settings``
         - ``207``
       * - ``POST /dsp/v1/inheritedSettings/list``
         - ``list_inherited_settings``
         - ``200``
       * - ``POST /dsp/v1/inheritedSettings/general``
         - ``create_general_settings``
         - ``207``
       * - ``POST /dsp/v1/inheritedSettings/general/delete``
         - ``delete_general_settings``
         - ``207``
       * - ``POST /dsp/v1/inheritedSettings/general/list``
         - ``list_general_settings``
         - ``200``

    ### Notes

    Plain ``application/json``, no version.

    **All three headers are required.**

    Four writes answer 207; the two lists answer 200.

    ### Example

    .. code-block:: python

        from ad_api.api import DspInheritedSettings

        client = DspInheritedSettings(account='my_account', debug=False)

        res = client.create_inherited_settings(...)
