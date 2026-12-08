Project Setup
*************

.. meta::
   :description: Prepare an aimms project for aimms PRO: add the PRO client and GUI libraries, change the procedures to run on the server and publish it.
   :keywords: aimms PRO, project setup, PRO library, server procedures, publish, aimmspack

To prepare a project to be used with the aimms PRO platform in its most basic Outline
form, you should perform the following steps:
 
* Add the aimms PRO Client and GUI libraries to your project,
* Modify the procedures that need to be executed at the server,
* Add an action to your GUI that opens the Request Manager page,
* Create a ``.aimmspack`` file and publish this to the server via the PRO portal as described in `aimms Application Management <appl-man.html>`_.


We will describe each of these steps. In addition, we describe the additional features offered by the aimms PRO framework that will allow you to create customized workflows between your client application and a server-side session executing your (optimization) requests.

.. toctree::
    :maxdepth: 1

    library
    basic-workflow
    conversion-to-pro
    pro-data-man
    advanced-workflows
    debugging-pro