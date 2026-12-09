How the assistant finds and opens pages
=======================================

.. meta::
   :description: Which pages of a WebUI app the assistant knows, how it decides which page a user means, and what runs when it opens a page.
   :keywords: SENSAI, page navigation, open page, workflow, menu, Action Upon Load, Action Upon Leave, page names, WebUI

Starting with WebUI 27.1.2, a user can ask the assistant to go to a page:
*"Take me to Demand forecast."* The assistant opens the page under the same rules
as when the user clicks it in the menu or the workflow panel. This page covers
which pages the assistant knows, how it decides which page is meant, and what the
user is told afterwards.

There is nothing to set up. The menu, workflow, page and access settings you
already have decide what the assistant can open. The assistant needs no
annotations and no instructions for this.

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

A page that is a step in more than one workflow can be opened when its step is
Active in at least one of them.

How the assistant decides which page is meant
---------------------------------------------

Users name pages the way they see them in the menu and the workflow panel. The
assistant matches their words against the names of the pages it knows, and uses
the context: the page the user is on, the current workflow step and the
conversation so far.

- **One page fits.** The assistant opens it. Case, extra spaces, straight or
  curly quotes and special characters such as ``&`` or an emoji do not matter.
- **Several pages fit.** The assistant asks which one is meant and lists the
  pages that fit. When the context makes one of them clear, it opens that page
  and names the others in its reply.
- **The words are close but not exact.** For a typo or a different word for the
  same thing, the assistant asks *"Did you mean ...?"* and opens the page
  after the user confirms.
- **No page fits.** The assistant opens nothing and says that the page does not
  exist or that the user has no permission to open it.
- **The user is already on the page.** The assistant says so and opens nothing.

The assistant talks about pages by their names only. It shows a page id only when
the user typed one or asked for it. As an app developer you can ask for a page by
its id, including a library page such as ``nav::overview``.

Pages with the same name
~~~~~~~~~~~~~~~~~~~~~~~~

Two pages can have the same name, for example a page of your project and a page
of a library you use, both called *Overview*. When a user asks for *Overview*,
the assistant opens the one that fits where the user is. If it cannot tell, it
lists the pages and asks which one is meant.

Users cannot yet see where each of those pages lives, so they may not know which
one to pick. Give distinct names to the pages your users open.

What runs when the assistant opens a page
-----------------------------------------

Opening a page through the assistant is the same as clicking it in the menu:

#. :aimms:elementparameter:`webui::CurrentPageId` and
   :aimms:elementparameter:`webui::TargetPageId` are set.
#. If the current page has an Action Upon Leave procedure, it runs. If it
   refuses to leave the page, the user stays on the current page.
#. If the new page has an Action Upon Load procedure, it runs. Then the one of
   its active tab page runs, if that page has one.

A page without these procedures opens straight away. See
:doc:`webui:page-settings` for both procedures. If aimms is busy, for
example solving, the assistant waits until it is done and then opens the page.

The assistant opens the page only in the browser tab where the user chats with it.
The browser :menuselection:`Back` button returns to the previous page, as after a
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

Current limits
--------------

- **No reason why.** When the user stays on the current page, the assistant does
  not say why. When a page cannot be opened, the assistant gives the same answer
  for a page that does not exist, a page the user has no access to and a workflow
  step that is not Active yet. It does not say which step unlocks the page.
- **No page locations.** The assistant cannot say where a page is in the menu or
  the workflow, or answer *"Where is page X?"*.
- **No side panels or dialogs.** The assistant does not yet know about the side
  panels and dialogs of the current page, and it cannot open them. Users open
  these themselves.

.. seealso::

   - :doc:`/sensai/apps/using-the-assistant`: what to tell your users.
   - :doc:`webui:workflow-panels`: workflow step states and redirects.

.. spelling:word-list::

   SENSAI
