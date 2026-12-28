Profiles
========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reference/2/profiles
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/profiles/3-0/openapi.yaml
    * - **Class**
      - ``ad_api.api.Profiles``

Profiles API allows you to retrieve information about Amazon Advertising profiles.

.. autoclass:: ad_api.api.Profiles
   :noindex:
   :no-members:

.. _profiles-list-profiles:

list_profiles
-------------

GET /v2/profiles -- listProfiles

Returns a list of profiles accessible to the user.

.. automethod:: ad_api.api.Profiles.list_profiles
   :noindex:

.. _profiles-update-profile:

update_profile
--------------

PUT /v2/profiles -- updateProfiles

Update the daily budget for one or more profiles. Note that this operation is only used for Sellers using Sponsored Products.

.. automethod:: ad_api.api.Profiles.update_profile
   :noindex:

.. _profiles-update-single-profile-assistant:

update_single_profile_assistant
-------------------------------

PUT /v2/profiles -- updateProfiles

Deprecated helper method to update the daily budget of a single profile. It calls the same operation as ``update_profile`` and is not a separate operation in the specification.

.. automethod:: ad_api.api.Profiles.update_single_profile_assistant
   :noindex:

.. _profiles-get-profile:

get_profile
-----------

GET /v2/profiles/{profileId} -- getProfileById

Returns a specific profile by its identifier.

.. automethod:: ad_api.api.Profiles.get_profile
   :noindex:
