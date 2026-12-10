AI Knowledge Bases
==================

.. meta::
   :description: Create knowledge bases on the AI Knowledge pages of the aimms Cloud Portal so that SENSAI answers from your own documents, and control where SENSAI uses them.
   :keywords: AI knowledge, knowledge base, SENSAI, aimms Cloud Portal, documents, bindings, RAG

A knowledge base lets SENSAI answer from your own documents instead of
only its general knowledge. You add documents to a knowledge base, the
Portal indexes them, and you choose where in your account SENSAI may use
them. When a question needs it, SENSAI searches the knowledge base and
answers from what it finds, usually naming the page it used.

The **Knowledge** pages are available to:

- **Account administrators**, who can create, change and delete the
  knowledge bases, documents and bindings of their own account.
- **Users with the knowledge viewer role** (``account_ai_knowledge_viewer``),
  who can see the knowledge bases of their account and use the
  **Search** tab, but cannot change anything.

Other users do not see the Knowledge pages. They still get answers from
the knowledge bases that are bound where they use SENSAI.

Knowledge bases belong to one account. Users in other accounts cannot
see them, and SENSAI in other accounts does not use them.

.. note::
   The Knowledge pages are only available if your account's contract
   includes the SENSAI knowledge base features (see the
   :doc:`Usage <newportal-usage>` page to check). If you are an account
   administrator and don't see **Knowledge** under **AI** in the
   sidebar, contact aimms support.

Opening the Knowledge Pages
---------------------------

In the Portal sidebar, select **AI** > **Knowledge**. The Knowledge
section has three pages:

- **Knowledge bases**: the knowledge bases of your account.
- **Stores**: where the indexes are kept. This page is read-only.
- **Effective**: which knowledge bases SENSAI uses in a given place (see
  `Checking Where a Knowledge Base Is Used`_).

Key Terms
---------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Term
     - Meaning
   * - Knowledge base
     - A named collection of documents that SENSAI can search.
   * - Document
     - One file or page in a knowledge base, such as a Markdown file.
   * - Chunk
     - A small piece of a document. SENSAI searches chunks, not whole
       documents.
   * - Embedding model
     - The model that turns each chunk into numbers, so that it can be
       found by meaning and not only by exact words.
   * - Store
     - Where the index is kept. For your account this is always
       ``default``.
   * - Generation
     - One complete build of the index. Only one generation is active at
       a time.
   * - Binding
     - A rule that says where SENSAI may use a knowledge base: which
       environment, app and surface in your account.
   * - Surface
     - Where the chat happens: ``portal`` is SENSAI in the Portal (see
       :doc:`portal-sensai`), ``aimms_session`` is SENSAI in a running
       aimms app, and ``aimms_ide`` is the AI assistant in the aimms IDE.

The Knowledge Bases Table
-------------------------

Each row in the table is one knowledge base. The table shows the **ID**,
**Display Name**, **Owner**, **Embedding Model**, **Store**, the number
of **Indexed**, **Pending** and **Failed** documents, the **Status** and
**Modified At** of each knowledge base. Use **Manage columns** in the
top-right toolbar to show or hide columns, and the **Filter** bar at the
top of the page to filter the list.

Creating a Knowledge Base
-------------------------

Click **New knowledge base** in the table toolbar. Fields marked with an
asterisk (\*) are required.

- **ID** \*: A unique name of 1 to 64 lower-case letters, digits, ``-``,
  ``_`` or ``.``, starting with a letter or digit, for example
  ``product-docs``. The ID cannot be changed later.
- **Display name**: The name people see, for example
  ``Product Documentation``.
- **Description**: What the knowledge base contains and when to use it.
  See the tip below.
- **Embedding model** \*: Only models that can index documents are
  offered. The model cannot be changed later, except by re-indexing (see
  `Rebuilding the Index`_).
- **Store**: ``default``. The store cannot be changed later.
- **Required feature**: The name of an account feature that a user must
  have for SENSAI to use the knowledge base. Leave empty to make it
  available to every user in the places it is bound to.
- **Status**: **Enabled** or **Disabled**. SENSAI never uses a disabled
  knowledge base.

.. tip::
   SENSAI only searches a knowledge base when the question matches its
   **Description**. Name the product, the topics and the kind of
   questions it answers, for example "User guide for the Portal: users,
   groups, apps, environments and release notes."

Click **Create** to save the knowledge base. It opens on its
**Documents** tab. The knowledge base is still empty, so add documents
next.

Adding Documents
----------------

Open the knowledge base and select the **Documents** tab. Supported
files are Markdown (``.md``), plain text (``.txt``) and HTML
(``.html``). PDF and Office files are not supported. Convert them to
Markdown or plain text first.

Importing Files or a Folder
^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Click **Import folder** in the toolbar.
#. Click **Choose files** or **Choose a folder**. Files of other types
   are skipped and listed.
#. Check the list. The file name becomes the key of each document, and
   its first ``#`` heading, or else its file name, becomes its title.
#. Click **Import**.

Each document can be up to 768 KiB, and one import can hold up to 1,000
documents.

Select **Replace every document with these** to import a complete set:
documents that are not among the new files are taken out of search.
Leave it cleared to add or update documents only.

.. note::
   If the **Import** button stays unavailable after you choose your
   files, one of the files is larger than 768 KiB. Remove it from the
   list or split it into smaller files.

Writing a Single Document
^^^^^^^^^^^^^^^^^^^^^^^^^

Click **New document** and enter a **Key**, a **Title** and the text.
The optional **Locator** is a web address of the original page, which
SENSAI can use to link to it.

Following the Indexing
^^^^^^^^^^^^^^^^^^^^^^

New documents show the state **pending** and then **indexed**. The
**Runs** tab shows the progress of each indexing run and refreshes every
2 seconds while a run is in progress. If a document shows **failed**,
hover over the state to see the error, fix the file and import it again.

Managing Documents
------------------

Viewing and Editing a Document
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Select a document and click **Open**. The document opens in read-only
mode. Click **Switch to preview** to see the formatted content.

Click **Edit** to change it, and click **Save** to apply your changes.
The document is indexed again automatically. If someone else saved the
document while you were editing it, a warning is shown. Click **Load
again** to see their version. Your unsaved changes are discarded.

Documents that come from a synced source cannot be edited in the
Portal, because the next sync brings the original back. Change them at
their source instead.

Downloading and Deleting Documents
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Select a document and click **Download** to save its text, or
**Delete** to remove it. A deleted document is no longer found by search
or used by SENSAI. To delete multiple documents at once, select the rows
you want and click **Delete** in the toolbar.

Testing Search Results
----------------------

The **Search** tab runs the same search that SENSAI runs. Use it to
check that your documents can be found before you let SENSAI use them.

#. Enter a question the way a user would ask it, for example
   "How do I add a user to an environment?"
#. In **Results**, enter the number of results you want.
#. Click **Search**.

Each result shows the title and section of the document, its web
address if it has one, and two values:

- **Similarity**: how close the meaning of the chunk is to the question.
- **Score**: the similarity combined with matching words.

The order of the results is set by a final ranking step that reads the
question and each chunk, so it does not always follow these two values.
The first result is the one judged most relevant.

.. note::
   Search always returns the closest chunks, even when none of them
   really match the question. A low **Similarity** on every result, for
   example around 0.2 or 0.3, usually means your documents do not cover
   the question.

Making SENSAI Use a Knowledge Base
----------------------------------

SENSAI never uses a knowledge base that has no binding, however many
documents it contains. A binding sets where in your account SENSAI may
use the knowledge base.

Creating a Binding
^^^^^^^^^^^^^^^^^^

Open the knowledge base, select the **Bindings** tab and click **New
binding**. For each part, select a value or leave it on **Any**:

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Part
     - What it limits
     - Typical choice
   * - **Account**
     - Your account. You cannot bind a knowledge base to another account
       or to all accounts.
     - Your account
   * - **Environment**
     - One environment, or all environments.
     - **Any**, or one environment to try the knowledge base first
   * - **User**
     - One user, or all users.
     - **Any**
   * - **App** and **Version**
     - One app, and optionally one exact version of that app.
     - **Any**
   * - **Surface**
     - Where the chat happens: ``portal``, ``aimms_session`` or
       ``aimms_ide``.
     - **Any**, or the surface your users use
   * - **Persona**, **Agent** and **Flow**
     - Advanced filters for specific assistants.
     - **Any**

The page shows a summary of the binding in plain words, for example
"Offered to anyone in environment Test of account my-account, in any app
or none, on every surface". Check the summary before you click
**Create**.

You can add more than one binding to a knowledge base, for example one
for each environment.

Disabling and Restoring a Binding
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To stop SENSAI from using a knowledge base in a place, open the binding,
click **Edit**, set it to **Disabled** and click **Save**. Every change
is kept under **Revisions**. Click **Roll back** next to an earlier
revision to restore it.

Example
^^^^^^^

A knowledge base with a binding for environment ``Test`` only:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Where the user uses SENSAI
     - Does SENSAI use the knowledge base?
   * - In the Portal, environment ``Test``
     - Yes. SENSAI names the knowledge base, answers from it and names
       the page it used.
   * - In the Portal, environment ``ROOT``
     - No. SENSAI answers from its general knowledge.
   * - In another account
     - No, never.

Checking It in SENSAI
^^^^^^^^^^^^^^^^^^^^^

Start a new conversation in a place the knowledge base is bound to and
ask: "Do you have any documentation or knowledge base you can search?"
SENSAI names the knowledge bases it can search. Then ask a question that
only your documents can answer.

.. note::
   If the label above the message box shows the page you are viewing,
   for example **Viewing: Knowledge bases**, click the **×** on the
   label first. Otherwise SENSAI may answer about that page instead.

Checking Where a Knowledge Base Is Used
---------------------------------------

The **Effective** page shows whether SENSAI uses a knowledge base in a
given place, without starting a conversation.

#. Select **AI** > **Knowledge** > **Effective**.
#. Set **Account** to **Specific** and enter your account name.
#. Set **Environment** to **Specific** and enter an environment name, or
   leave it on **Any**. Leave the other parts on **Any**, or narrow them
   down.
#. Click **Show**.

Each knowledge base with a matching binding is listed. The **Offered**
column shows **Yes** or **No**, with the reason:

.. list-table::
   :header-rows: 1
   :widths: 35 35 30

   * - Message
     - Meaning
     - What to do
   * - **Yes**
     - SENSAI may use the knowledge base in this place.
     - Nothing.
   * - No binding meets this place.
     - No binding covers this place.
     - Add a binding, or widen an existing one.
   * - The binding is disabled.
     - The binding exists but is disabled.
     - Enable the binding.
   * - The knowledge base is disabled.
     - The knowledge base is disabled on its **Details** tab.
     - Edit the knowledge base and set its status to **Enabled**.

The **Entitlement** column shows the feature that a user needs, or
**Ungated** if none is needed. The Effective page does not check whether
a user has that feature. This is checked when the user chats with
SENSAI.

Rebuilding the Index
--------------------

A generation is one complete index of a knowledge base. Adding and
editing documents updates the active generation automatically. Use the
**Generations** tab only when you want to switch to another embedding
model.

#. Click **Re-index** and select the embedding model. A new generation
   is built next to the active one, so SENSAI keeps working in the
   meantime.
#. When the new generation shows the state **ready**, select it and
   click **Activate**. Searches switch to it straight away.
#. If the results get worse, select the previous generation and click
   **Roll back**.
#. Once you are happy with the new generation, you can delete the old
   one.

You cannot delete the active generation. Deleting a generation removes
its chunks, so you cannot roll back to it afterwards. Deleting can take
a while; the dialog closes by itself when it is done.

Indexing and re-indexing use embedding tokens, which count toward your
account's SENSAI usage. A re-index indexes every document again.

Changing and Restoring a Knowledge Base
---------------------------------------

Open the knowledge base and select the **Details** tab. Click **Edit**
to change the **Display name**, **Description**, **Required feature** or
**Status**, and click **Save**. The **ID**, **Store** and **Embedding
model** cannot be changed. If someone else saved the knowledge base in
the meantime, you are asked to reload it instead of overwriting their
change.

Every save creates a new version. To see an earlier version, select it
from the **Version** list, for example ``v1 - admin``. Click **Roll back
to** followed by the version number, for example **Roll back to v1**, to
restore it. Rolling back does not change the documents or the index.

Deleting a Knowledge Base
-------------------------

Open the knowledge base and click **Delete** in the top-right corner.
You are asked to confirm before the knowledge base is deleted.

Limits
------

- Supported files: ``.md``, ``.txt`` and ``.html``.
- Up to 768 KiB per document and 1,000 documents per import.
- Your account's contract sets how many knowledge bases and how much
  storage your account can use.
- The SENSAI chat panel does not list sources under its answers. SENSAI
  names the pages it used in the text of its answer.

Troubleshooting
---------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Problem
     - What to check
   * - SENSAI does not use the knowledge base.
     - On the **Effective** page, check that a binding covers the place,
       and that both the binding and the knowledge base are enabled.
       Check that the **Surface** of the binding matches where the user
       uses SENSAI.
   * - The Effective page shows **Yes**, but SENSAI still does not use
       the knowledge base.
     - The knowledge base has a **Required feature** that the user's
       account does not have. After any change, start a new
       conversation.
   * - SENSAI answers about the Portal page instead.
     - Click the **×** on the **Viewing** label and ask again.
   * - The **Import** button stays unavailable.
     - A file is larger than 768 KiB. Remove it or split it.
   * - A document shows **failed**.
     - Hover over the state to see the error. Fix the file and import it
       again.
   * - Search finds the wrong passages.
     - Use clear headings and one topic per section in your documents.
       Also check the **Description** of the knowledge base.
