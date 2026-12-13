Pixie Random Walk | Algorithm 2
===============================

1. What the algorithm does
--------------------------
Recommend Pins for one starting Pin and a user's language and topic.
Each step selects a Board and then a Pin, favoring matching neighbors on
both moves. After a short walk, start again at the query. The program can
stop before the step target once enough Pins have enough visits.

2. Files in this folder
-----------------------
pixie_random_walk.py - Personalized moves, early stopping and ranking.
sample_graph.py - 17 synthetic Pins, 9 Boards and their language/topic tags.
test_walk.py - Three optional checks using Python's unittest module.
README.txt - This guide.

3. Python version
-----------------
Use Python 3.10 or newer. The example below was run with Python 3.12.16.
If you need Python, get it from https://www.python.org/downloads/ and
enable "Add Python to PATH" if the Windows installer offers that option.

4. Dependencies
---------------
All imports come from Python's standard library or files in this folder.
There is nothing to install with pip. The example runs offline.

5. Open a terminal in the folder
--------------------------------
Extract the ZIP first. Find the folder named pixie_random_walk
that contains this README.txt. Keep its files together.

Windows: Open that folder in File Explorer. Click the address bar,
type cmd and press Enter.
macOS: In Finder, Control-click the folder and choose New Terminal at
Folder, sometimes listed under Services.
Linux: Open the folder in your file manager, right-click an empty area
and choose Open in Terminal.

6. Run the example
------------------
Enter the two lines for your system, one at a time. The first checks
your Python version. The second runs the program.

Windows:
    python --version
    python pixie_random_walk.py

macOS or Linux:
    python3 --version
    python3 pixie_random_walk.py

Optional checks with the original sample data (expect three tests and OK):
    Windows:        python -m unittest -v
    macOS or Linux: python3 -m unittest -v

7. Expected output
------------------
Query: Iced latte | Preferences: en, coffee
Target: 1000 | Steps taken: 393 (early stop)
Pins with at least 30 visits: 6
Rank  Pin                   Visits
   1  Cold brew                 76
   2  Oat latte                 65
   3  Espresso                  37
   4  Cinnamon roll             33
   5  Espresso tonic            30

Six Pins reached 30 visits, including the query, so the program stopped
after 393 steps. The table shows the five most visited other Pins. The
visit threshold controls stopping. A Pin can still appear in the table
with fewer visits than that threshold.

8. Change the inputs
--------------------
Open pixie_random_walk.py in a text editor. Edit the
settings near the top, save, then repeat the run command in step 6.

- QUERY = "Iced latte" must match a Pin name in sample_graph.py.
- Change USER = ("en", "coffee") to USER = ("es", "coffee") to favor
  Spanish coffee ideas. With the original seed, Cafe con hielo moves
  to first place. Other topics include "drinks", "breakfast" and "baking".
- N = 1000 is the step target. ALPHA = 0.4 controls walk length.
- N_P = 5 is the distinct-Pin threshold. N_V = 30 is the required visits
  per Pin. Use whole numbers with N >= 1, N_P >= 0 and N_V >= 1.
- SEED = 42 makes runs repeatable with the same Python version, data and
  settings. Use a different integer to try another random sequence.
- TOP_K = 5 shows up to five recommendations. Use a positive integer.

Edit BOARDS in sample_graph.py to change which Pins appear together. Each
key names a Board and its list contains the saved Pins. A Pin may appear
on several Boards. Keep each list nonempty and avoid duplicate entries
within a Board. The reverse links are built automatically.

Add a matching PIN_FEATURES entry for every new Pin and a BOARD_FEATURES
entry for every new Board. Each value is a (language, topic) pair. For
example, to add a Pin to "Coffee at home", append "Flat white" inside
that Board's list and add this line inside PIN_FEATURES:

    "Flat white": ("en", "coffee"),

Paper details and example choices
---------------------------------
Section 3.1, pages 3-4, describes the bias and stopping rules. The example
uses synthetic data and small thresholds. It ranks raw counts, omits the
query only from the displayed recommendations and breaks ties by Pin name.

Algorithm 2, line 13, uses nHighVisited > n_p. The prose says "at least"
n_p. The code follows the printed strict comparison, so N_P = 5 requires
six distinct Pins. A Pin qualifies only once, when its count first equals
N_V. A return to the query counts, but starting a walk there does not.
Stopping is checked after the walk, even if a Pin qualifies halfway through.
Set N_P = 17 to disable early stopping on this 17-Pin graph.

The paper favors edges matching a user's interests and language. This
example gives each move the destination's features. Its sampling weight
starts at 1, gains 3 for matching language and 2 for matching topic. The
chance of choosing a neighbor is its weight divided by the sum of all
neighbor weights. Both directions use this rule. These values and Python's
weighted sampling are demo choices. Every edge stays reachable.

The paper leaves SampleWalkLength(alpha) unspecified. This example uses a
positive geometric length. Each step ends the walk with probability ALPHA,
so P(L = k) = (1 - ALPHA)^(k - 1) * ALPHA for k >= 1. The mean is 1/ALPHA.
Use 0 < ALPHA <= 1. At 1, every walk takes exactly one step. The program
samples the length before walking and checks the budget after the entire
walk. The last walk can therefore take the total past its target.

Source: Eksombatchai et al., "Pixie: A System for Recommending 3+ Billion
Items to 200+ Million Users in Real-Time" (arXiv:1711.07601v1).
