Posts API
=========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/posts
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Posts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Posts_prod_3p.json>`_
    * - **Class**
      - not implemented

.. admonition:: Note
   :class: note

   The Posts API was discontinued by Amazon as of June 3, 2025: new users can no
   longer make requests, creation of new Posts was discontinued after June 16,
   2025, and the full shut-off date was July 31, 2025. This page is kept to
   replicate the vendor documentation structure.

Posts operations. This library does not implement the Posts API: Amazon shut it
down before it was added, so there is no client class for these endpoints.

.. _posts-create-post:

CreatePost
----------

POST /bp/v2/posts -- Create a Post

.. _posts-list-posts:

ListPosts
---------

POST /bp/v2/posts/list -- Get posts data along with performance metrics for each post

.. _posts-get-post:

GetPost
-------

GET /bp/v2/posts/{postId} -- Get a post

.. _posts-update-post:

UpdatePost
----------

PUT /bp/v2/posts/{postId} -- Update a Post's data

.. _posts-submit-post-for-review:

SubmitPostForReview
-------------------

PUT /bp/v2/posts/{postId}/submitForReview -- Submit a Post for review

.. _posts-withdraw-post:

WithdrawPost
------------

PUT /bp/v2/posts/{postId}/unpublish -- Unpublish a Post from Amazon

.. _posts-get-post-products:

GetPostProducts
---------------

GET /bp/v2/products/list -- Get information for a list of products

.. _posts-list-profiles:

ListProfiles
------------

GET /bp/v2/profiles -- Get a list of Post Profiles that the advertiser has access to

.. _posts-get-profile:

GetProfile
----------

GET /bp/v2/profiles/{profileId} -- Get information for a Post Profile

.. _posts-get-profile-metrics:

GetProfileMetrics
-----------------

POST /bp/v2/profiles/{profileId}/metrics -- Get brand level performance metrics from Posts

.. _posts-get-report-download-link:

GetReportDownloadLink
---------------------

GET /bp/v2/profiles/{profileId}/metrics/download -- Get a URL to download a metrics report for the Post Profile
