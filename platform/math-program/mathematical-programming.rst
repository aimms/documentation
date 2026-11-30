Mathematical Programming
===========================

.. meta::
   :description: What mathematical programming is: optimize an objective over decision variables and parameters, and the problem types and solvers aimms supports.
   :keywords: mathematical programming, optimization, objective function, decision variables, solvers, problem types

Mathematical Programming (MP) problems involve the optimization of an objective function that depends on a set of decision variables and fixed parameters. The decision variables, that can be integer or continuous, can have bounds and/or constraints limiting the solution space. The characteristics of the variables and constraints determine the mathematical programming type.

AIMMS as Mathematical Programming Software
------------------------------------------------------------
Here are some of the benefits of using AIMMS as Mathematical Programming Software for optimization:

* Highly focused on MP: Our Mathematical Programming software focuses on providing specific functionality to facilitate modeling mathematical programming problems and deploying these mathematical programming models. The models can be LP, MIP, NLP and CP or a combination thereof; feeding each other or in an integrated way to solve e.g. MINLP’s.
* Interface for solvers: AIMMS provides a direct and fast interface to the best available solvers by a simple ‘solve’ statement; if needed, the use and performance of :doc:`Mathematical Programming solvers <../solvers/solvers>` can be adjusted via option settings and callbacks.
* Extended analytics tools: Investigating solver statistics, solution inspection and analysis are possible through several diagnostics tools such as the :doc:`Mathematical Program Inspector <creating-and-managing-a-model/the-math-program-inspector/index>`.
* Completeness: The completeness of our Mathematical Programming software makes it possible to read data from any source in a matter of a few clicks (database, Excel, XML, txt file, etc.) and visualize & control the input and results in a fully customizable interactive user interface.

Mathematical Programming Solvers
---------------------------------
AIMMS – Mathematical Programming Software offers interfaces to many mathematical programming solvers for optimizing a broad class of mathematical programming types. Please see the full list of available :doc:`Mathematical Programming solvers <../solvers/solvers>` and the mathematical programming types that each solver can handle.

Mathematical Programming Types
---------------------------------
Read more about the broad class of mathematical programs AIMMS supports:

* :doc:`Linear Programming <linear-programming>`
* :doc:`Mixed Integer Programming <mixed-integer-programming>`
* :doc:`Constraint Programming <constraint-programming>`
* :doc:`Nonlinear Programming <nonlinear-programming>`
* :doc:`Mixed Integer Nonlinear Programming <mixed-integer-nonlinear-programming>`
* :doc:`Other Mathematical Programming Types <other-mp>`

AIMMS Mathematical Programming software also offers support for the following advanced mathematical Optimization features (See the AIMMS Help inside the AIMMS IDE for more details):

* Robust Optimization
* Stochastic Programming
* :doc:`Advanced Algorithms <../solvers/advanced-algorithms>` for Mathematical Programs