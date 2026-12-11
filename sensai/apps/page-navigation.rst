How the assistant finds and opens pages
=======================================

.. meta::
   :description: Which pages of a WebUI app the assistant knows, how it decides which page a user means, and what runs when it opens a page.
   :keywords: SENSAI, page navigation, open page, workflow, menu, Action Upon Load, Action Upon Leave, page names, WebUI, WebUI State Support

Starting with WebUI 27.1.2, a user can ask the assistant to go to a page:
*"Take me to Demand forecast."* The assistant opens the page under the same rules
as when the user clicks it in the menu or the workflow panel. This page covers
which pages the assistant knows, how it decides which page is meant, and what the
user is told afterwards.

Page navigation needs
:ref:`WebUI State Support <webui:public-webui-frontend-state-support-declarations>`:
the assistant uses it to know which WebUI tabs are open and which one the user
last interacted with. Starting with WebUI 26.11, WebUI State Support is on by
default. An app that had it switched off before keeps that setting after the
upgrade. If it is off, every request to open a page fails with the message
"No WebUI tab is open." To switch it on, see :doc:`webui:experimental-features`.

Apart from that, there is nothing to set up. The menu, workflow, page and access
settings you already have decide what the assistant can open. The assistant
needs no annotations and no instructions for this.

Which pages the assistant knows
-------------------------------

The assistant knows only the pages the user can reach from the menu or the
workflow panel. It is the same for end users and for app developers.

It leaves out:

- pages that are hidden or inactive in the menu, unless they are an Active
  workflow step (see below),
- workflow steps that are Inactive or Hidden,
- pages the user has no access to,
- pages that you see only in the
  :doc:`Page Manager <webui:page-manager>`,
- side panels and dialog pages.

The list follows the workflow as it is now. When a step becomes Active, the
assistant can open it the next time the user asks. When it becomes Inactive or
Hidden, the assistant can no longer open it.

A user can ask *"Which pages can I open?"*. The assistant shows the pages as a
tree: the current page first, then the menu by folder, then each workflow.

When the menu and the workflow disagree
---------------------------------------

For a page that is a step in a workflow, the
:doc:`workflow step state <webui:workflow-panels>` decides and the menu is
ignored. This is the same rule WebUI follows when the user clicks the page in the
menu.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Menu item
     - Workflow step
     - Can the assistant open it?
   * - Active
     - Active
     - Yes
   * - Inactive or hidden
     - Active
     - Yes
   * - Active
     - Inactive or Hidden
     - No
   * - Visible and active
     - Not a step
     - Yes
   * - Inactive or hidden
     - Not a step
     - No

When a page is a step in more than one workflow, the assistant checks only one of
them: the workflow shown in the workflow panel, or else the first workflow. The
page is listed only when its step is Active in that workflow.

How the assistant decides which page is meant
---------------------------------------------

Users name pages the way they see them in the menu and the workflow panel. The
assistant matches their words against the names of the pages it knows.

- **One page fits.** The assistant opens it. Case, extra spaces, straight or
  curly quotes and special characters such as ``&`` or an emoji do not matter.
- **Several pages fit.** The assistant picks the page nearest to the page the
  user is on: first a step in the same workflow, then a page in the same menu
  folder or below it, then a page of the same library. When exactly one page is
  nearest, it opens that page and says which one it opened, for example
  *"Summary under Sales"*. It does not list the other pages.
- **The assistant is not sure.** For a typo, other words for the same thing, or
  several pages that are equally near, the assistant opens nothing. It shows a
  numbered list of the pages that may be meant and ends with *"You can answer
  with the number."*
- **No page fits.** The assistant opens nothing and says that the page does not
  exist or that the user has no permission to open it.
- **The user is already on the page.** The assistant says so and opens nothing.

The assistant talks about pages by their names only. It shows a page id only when
the user typed one. As an app developer you can ask for a page by
its id, including a library page such as ``nav::overview``.

Pages with the same name
~~~~~~~~~~~~~~~~~~~~~~~~

Two pages can have the same name, for example a page of your project and a page
of a library you use, both called *Overview*. When a user asks for *Overview*,
the assistant opens the one nearest to where the user is. If it cannot tell, it
asks, and names each page with its location: ``<folder> > <page>`` for a menu
page, ``<workflow> > <step>`` for a workflow step and ``(<library>) <page>`` for a
library page.

Give distinct names to the pages your users open, so they do not have to choose.

What runs when the assistant opens a page
-----------------------------------------

Opening a page through the assistant is the same as clicking it in the menu.
If the current page has an Action Upon Leave procedure, it runs first. If it
refuses to leave the page, the user stays on the current page. Then, if the new
page has an Action Upon Load procedure, it runs.
:aimms:elementparameter:`webui::TargetPageId` and
:aimms:elementparameter:`webui::CurrentPageId` get the same values as after a
click, so procedures that read them work as before.

See :doc:`webui:page-settings` for both procedures. If aimms is busy, for
example solving, the assistant waits until it is done and then opens the page.

The assistant opens the page in the WebUI tab the user last interacted with.
Chatting with the assistant counts, so this is normally the tab where the user
chats. The browser :menuselection:`Back` button returns to the previous page, as after a
click in the menu.

What the user is told
---------------------

The assistant tells the user what happened, not what it asked for. It never says
it opened a page unless that page is now shown.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - What happened
     - What the assistant says
   * - The page opened
     - It names the page.
   * - WebUI showed a different page
     - It names the page that is now shown.
   * - The user stayed on the current page, for example because Action Upon
       Leave refused
     - It says the page did not open and names the page the user is still on.
   * - The page is not one the assistant knows
     - It says the page does not exist or the user has no permission to open it.
   * - WebUI State Support is switched off in the app
     - Every request fails with "No WebUI tab is open."

Current limits
--------------

- **No reason why.** When the user stays on the current page, the assistant does
  not say why. When a page cannot be opened, the assistant gives the same answer
  for a page that does not exist, a page the user has no access to and a workflow
  step that is not Active yet. It does not say which step unlocks the page.
- **No side panels or dialogs.** The assistant does not yet know about the side
  panels and dialogs of the current page, and it cannot open them. Users open
  these themselves.

.. seealso::

   - :doc:`/sensai/apps/using-the-assistant`: what to tell your users.
   - :doc:`webui:workflow-panels`: workflow step states and redirects.

.. spelling:word-list::

   SENSAI
