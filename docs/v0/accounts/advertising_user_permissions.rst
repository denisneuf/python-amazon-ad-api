User permissions
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/user-permissions
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertisingUserPermissionsManagement_prod_3p.json
    * - **Class**
      - ``ad_api.api.AdvertisingUserPermissions``

Authorization and Permission management for your Amazon Ads Accounts.

.. autoclass:: ad_api.api.AdvertisingUserPermissions
   :noindex:
   :no-members:

.. _advertising-user-permissions-update-user-permissions-section:

Update User Permissions
-----------------------

.. _advertising-user-permissions-update-user-permissions:

update_user_permissions
~~~~~~~~~~~~~~~~~~~~~~~

PUT /userPermissions -- UpdateUserPermissions

Update user permissions for advertising accounts.

.. automethod:: ad_api.api.AdvertisingUserPermissions.update_user_permissions
   :noindex:

.. _advertising-user-permissions-delete-user-permissions-section:

Delete User Permissions
-----------------------

.. _advertising-user-permissions-delete-user-permissions:

delete_user_permissions
~~~~~~~~~~~~~~~~~~~~~~~

POST /userPermissions/delete -- DeleteUserPermissions

Delete user permissions for advertising accounts.

.. automethod:: ad_api.api.AdvertisingUserPermissions.delete_user_permissions
   :noindex:

.. _advertising-user-permissions-query-user-permissions-section:

Query User Permissions
----------------------

.. _advertising-user-permissions-query-user-permissions:

query_user_permissions
~~~~~~~~~~~~~~~~~~~~~~

POST /userPermissions/list -- QueryUserPermissions

Query user permissions for advertising accounts.

.. automethod:: ad_api.api.AdvertisingUserPermissions.query_user_permissions
   :noindex:

.. _advertising-user-permissions-query-user-roles-section:

Query User Roles
----------------

.. _advertising-user-permissions-query-user-roles:

query_user_roles
~~~~~~~~~~~~~~~~

POST /userRoles/list -- QueryUserRoles

Query user roles for advertising accounts.

.. automethod:: ad_api.api.AdvertisingUserPermissions.query_user_roles
   :noindex:

.. _advertising-user-permissions-list-users-section:

List Users
----------

.. _advertising-user-permissions-list-users:

list_users
~~~~~~~~~~

POST /users/list -- ListUsers

List users for advertising accounts.

.. automethod:: ad_api.api.AdvertisingUserPermissions.list_users
   :noindex:
