App Development & Publishing
****************************

.. meta::
   :description: Prepare an aimms project for the aimms Cloud Platform: add the PRO client and GUI libraries, change the procedures to run on the server and publish.
   :keywords: app development, publishing, aimms Cloud, aimms PRO library, server procedures, aimmspack

To prepare an aimms project for use on the aimms Cloud Platform, perform the following steps:

* Add the aimms PRO Client and GUI libraries to your project.
* Modify the procedures that need to be executed on the server side.
* Add an action to your GUI that opens the Request Manager page.
* Create a ``.aimmspack`` file and publish it to the Cloud via the Portal, as described in `Apps (aimms Application Management) <newportal-apps.html>`_.

Each of these steps is described in the sections below. In addition, we describe the additional features offered by the aimms PRO framework that allow you to create customized workflows between your client application and a server-side session executing your (optimization) requests.

.. toctree::
    :maxdepth: 1

    aimms-releases
    library
    basic-workflow
    pro-data-man
    advanced-workflows
    account-info
    debugging-pro
