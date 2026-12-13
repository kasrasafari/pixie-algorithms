Pixie Random Walk Multiple | Algorithm 3
========================================

1. What the algorithm does
--------------------------
Start with several Pins, each carrying an importance weight. Give each
query a step target based on its weight and number of Boards. Run a
separate personalized walk process for each query, then combine the
visit counts. The Multi-hit Booster rewards Pins reached from several
queries, even when another Pin has the same total number of visits.

2. Files in this folder
-----------------------
pixie_random_walk_multiple.py - Step allocation, walks, scoring and ranking.
walk.py - This folder's own copy of the single-query Algorithm 2 logic.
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
Extract the ZIP first. Find the folder named pixie_random_walk_multiple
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
    python pixie_random_walk_multiple.py

macOS or Linux:
    python3 --version
    python3 pixie_random_walk_multiple.py

Optional checks with the original sample data (expect three tests and OK):
    Windows:        python -m unittest -v
    macOS or Linux: python3 -m unittest -v

7. Expected output
------------------
Preferences: en, baking | N = 1200
ID  Query                 Weight  Target  Steps  Stop
Q1  Iced latte               1.2     584    367  early
Q2  Cinnamon roll              1     405    408  target
Q3  Blueberry muffin         0.7     216    217  target

Rank  Pin                   Q1     Q2     Q3        Score
   1  Almond croissant       40     87     40      482.97
   2  Oat latte              50     51      5      270.56
   3  Banana bread            8     29     43      218.18
   4  Cold brew              55      8      4      149.93
   5  Iced tea               20      7     25      146.84

The first table identifies the queries. Target is the allocated number
of steps. The Steps column shows actual steps taken. Q1 stopped early. Q2 and Q3
finished their final walks just past their targets.

In the second table, Q1, Q2 and Q3 show visits from each query. Almond
croissant scores (sqrt(40) + sqrt(87) + sqrt(40))^2 = 482.97 after rounding.
Scores determine rank and are displayed to two decimal places.

8. Change the inputs
--------------------
Open pixie_random_walk_multiple.py in a text editor. Edit the
settings near the top, save, then repeat the run command in step 6.

- QUERY_WEIGHTS maps exact Pin names to importance weights. For a
  two-query example, replace the whole assignment with this line:

    QUERY_WEIGHTS = {"Iced latte": 1.0, "Cinnamon roll": 1.0}

  Use distinct names and finite nonnegative numbers. For useful results
  give at least one query enough weight to receive a step.
- USER = ("en", "baking") favors English baking ideas. Try ("es", "coffee").
- N = 1200 sets the scale for allocation. ALPHA = 0.4 controls walk length.
- N_P = 5 and N_V = 40 control early stopping separately for each query.
  Use whole numbers with N >= 1, N_P >= 0 and N_V >= 1.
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
Section 3.1, pages 4-5, gives the following formulas. Here d_q counts
Boards containing query q. C is the largest degree among ALL Pins.
In this example C = 4. Q is the set of queries.

  (1) s_q = d_q * (C - log(d_q))
  (2) N_q = w_q * N * s_q / sum(s_r for r in Q)
  (3) V[p] = (sum(sqrt(V_q[p]) for q in Q))^2

Equation 2 puts w_q only in the numerator. The targets can sum to a
different value from N, here 1,205. This implementation uses natural
logarithms and Python round() on each target (ties to even). A zero
target skips that query's walks. The demo supplies weights directly,
as in Algorithm 3. The chosen weights illustrate user preferences.

Each query has its own counter V_q and a generator seeded with the string
formed from SEED, a colon and the Pin name. Unused steps stay unused.
Missing visits in equation 3 count as zero. The query weights have
already affected the targets, so there is no second weighting. With 9
and 4 visits the score is 25, while 13 and 0 visits give 13. The example
hides all query Pins only at display time and breaks ties by Pin name.

Algorithm 3 calls Algorithm 2 without listing the two thresholds. This
demo passes the same N_P and N_V to each independent call.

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
