Basic Random Walk | Algorithm 1
===============================

1. What the algorithm does
--------------------------
Start at a query Pin, pick one of its Boards uniformly, then pick a Pin
uniformly from that Board. This is one step. Count the destination Pin and
continue from it. Each new walk starts back at the query. The Pins visited
most often become recommendations. The example uses 17 Pins and 9 Boards.

2. Files in this folder
-----------------------
basic_random_walk.py - Walk sampling, visit counting and ranking.
sample_graph.py - Synthetic Boards, Pins and reverse links.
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
Extract the ZIP first. Find the folder named basic_random_walk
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
    python basic_random_walk.py

macOS or Linux:
    python3 --version
    python3 basic_random_walk.py

Optional checks with the original sample data (expect three tests and OK):
    Windows:        python -m unittest -v
    macOS or Linux: python3 -m unittest -v

7. Expected output
------------------
Query: Iced latte | Target: 1000 | Steps taken: 1004
Rank  Pin                   Visits
   1  Cold brew                173
   2  Oat latte                104
   3  Iced tea                  73
   4  Espresso                  64
   5  Cafe con hielo            61

The last walk ends at 1,004 steps. Cold brew is the highest-ranked
candidate with 173 visits. Only the top five other Pins are shown, so
the displayed counts need not add up to the number of steps.

8. Change the inputs
--------------------
Open basic_random_walk.py in a text editor. Edit the
settings near the top, save, then repeat the run command in step 6.

- QUERY = "Iced latte" selects a Pin. Try QUERY = "Cinnamon roll" to
  explore baking ideas. Use the exact spelling from sample_graph.py.
- N = 1000 is the target number of steps across walks. Use a positive
  integer. ALPHA = 0.4 sets the typical length of each walk.
- SEED = 42 makes runs repeatable with the same Python version, data and
  settings. Use a different integer to try another random sequence.
- TOP_K = 5 shows up to five recommendations. Use a positive integer.

Edit BOARDS in sample_graph.py to change which Pins appear together. Each
key names a Board and its list contains the saved Pins. A Pin may appear
on several Boards. Keep each list nonempty and avoid duplicate entries
within a Board. The reverse links are built automatically.

Paper details and example choices
---------------------------------
Section 3.1, page 3, defines a step as Pin -> Board -> Pin. The returned
Counter holds raw visits V. Starting a walk adds no visit. A sampled move
back to the query adds one, even if the Pin does not change. The example
hides the query only when displaying results and breaks ties by Pin name.
The graph, parameter values and display rules are example choices.

The paper leaves SampleWalkLength(alpha) unspecified. This example uses a
positive geometric length. Each step ends the walk with probability ALPHA,
so P(L = k) = (1 - ALPHA)^(k - 1) * ALPHA for k >= 1. The mean is 1/ALPHA.
Use 0 < ALPHA <= 1. At 1, every walk takes exactly one step. The program
samples the length before walking and checks the budget after the entire
walk. The last walk can therefore take the total past its target.

Source: Eksombatchai et al., "Pixie: A System for Recommending 3+ Billion
Items to 200+ Million Users in Real-Time" (arXiv:1711.07601v1).
