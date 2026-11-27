# Lecture 11 — 3D Graphs, Data Visualization, and MP4 Animations

## Table of Contents

1. [Learning Goals](#learning-goals)
2. [From 2D to 3D Thinking](#1-from-2d-to-3d-thinking)
3. [Creating 3D Plots with Matplotlib](#2-creating-3d-plots-with-matplotlib)
4. [3D Scatter Plots](#3-3d-scatter-plots)
5. [A Meaningful Scientific 3D Example](#4-a-meaningful-scientific-3d-example)
6. [3D Line Plots](#5-3d-line-plots)
7. [Introduction to Animation](#6-from-a-static-graph-to-an-animation)
8. [The Animation Building Blocks](#7-the-animation-building-blocks)
9. [Build an Animation Step by Step](#8-build-a-sine-wave-animation-step-by-step)
10. [Understand Frames and Slicing](#9-understand-frames-and-slicing)
11. [FuncAnimation in Detail](#10-connect-the-parts-with-funcanimation)
12. [Debugging Animation Logic](#11-debugging-animation-logic)
13. [Saving an Animation as MP4](#12-saving-an-animation-as-mp4)
14. [3D Animation Concept](#13-extending-the-idea-to-3d-motion)
15. [LIA Application: Water Quality MP4](#14-apply-the-workflow-to-the-water-quality-lia)
16. [Student Practice and Presentation Preparation](#15-student-practice-and-presentation-preparation)
17. [Key Takeaways](#key-takeaways)

---

# Learning Goals

By the end of this lecture, you should be able to:

- explain the difference between 2D and 3D observations;
- create 3D scatter plots and 3D line plots using Matplotlib;
- explain the relationship between `x`, `y`, and `z` data;
- explain what `projection='3d'` does;
- distinguish a static visualization from an animation;
- explain the roles of a **frame**, a **graphical object**, and an **update function**;
- build an animation using Matplotlib's `FuncAnimation`;
- use array slicing to reveal data progressively;
- save an animation as an MP4 using FFmpeg;
- debug data, frame logic, plotting, and video-export problems systematically;
- apply the same workflow to an animation in your LIA project;
- explain what an animation communicates and identify its limitations.

## How this lecture prepares you for the LIA

The lecture follows a deliberate progression:

```text
Understand 3D data and graphs
            ↓
Understand what an animation does
            ↓
Build and trace a small animation
            ↓
Understand FuncAnimation and frames
            ↓
Save and verify an MP4 file
            ↓
Apply the same ideas to your own LIA data
```

Do not jump directly to the LIA MP4 code. First make sure you understand the small examples. The LIA animation is an application of the same ideas, not a completely new programming technique.

---

# 1. From 2D to 3D Thinking

In a normal 2D graph, each observation can be represented by:

```text
(x, y)
```

For example:

```python
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]
```

The observations are:

```text
(1, 2)
(2, 4)
(3, 6)
(4, 8)
```

A 3D graph adds another coordinate:

```text
(x, y, z)
```

For example:

```python
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]
z = [5, 6, 7, 8]
```

The observations are:

```text
(1, 2, 5)
(2, 4, 6)
(3, 6, 7)
(4, 8, 8)
```

## Think before you run

If:

```python
x = [1, 2, 3]
y = [10, 20, 30]
z = [100, 200, 300]
```

then:

```python
x[1]  # 2
y[1]  # 20
z[1]  # 200
```

represents one observation:

```text
(2, 20, 200)
```

The three lists are not three unrelated datasets. They are three coordinates describing the same observation.

### Important rule

For a simple point-by-point 3D plot:

```text
len(x) == len(y) == len(z)
```

should normally be true. The values at the same index belong to the same observation.

---

# 2. Creating 3D Plots with Matplotlib

A basic Matplotlib 3D plot follows this structure:

```python
import matplotlib.pyplot as plt

fig = plt.figure()

ax = fig.add_subplot(
    111,
    projection='3d'
)

ax.scatter(x, y, z)

plt.show()
```

The important line is:

```python
ax = fig.add_subplot(111, projection='3d')
```

It creates a 3D set of axes.

## What does `111` mean?

For now, think of:

```python
111
```

as saying:

```text
1 row
1 column
first plotting area
```

The important new idea is:

```python
projection='3d'
```

Without it, the axes are ordinary 2D axes.

---

# 3. 3D Scatter Plots

A scatter plot represents individual observations as points.

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(100)
y = np.random.rand(100)
z = np.random.rand(100)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z)

ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_zlabel('Z Axis')

plt.show()
```

## Read the program before running it

There are four major stages:

```text
1. Create data
       ↓
2. Create figure
       ↓
3. Create 3D axes
       ↓
4. Plot and label data
```

### Predict

Before running the program:

```python
x = np.random.rand(100)
y = np.random.rand(100)
z = np.random.rand(100)
```

- What range of values do you expect?
- What happens if you replace `100` with `5`?
- Why do all three arrays need compatible lengths?

### Answers

1. **Expected range:** `np.random.rand(100)` generates 100 random floating-point values in the interval \([0, 1)\). Zero is possible; one is excluded.
2. **Replacing `100` with `5`:** Each array contains five values instead of 100. The scatter plot displays five points instead of 100.
3. **Compatible lengths:** Each x-value, y-value, and z-value describes one observation in 3D space. The arrays must contain the same number of values so that Matplotlib can pair them into complete `(x, y, z)` points. For example, `x[0]`, `y[0]`, and `z[0]` form the first point.

---

# 4. A Meaningful Scientific 3D Example

Random data is useful for learning syntax, but scientific visualization becomes more meaningful when the variables have a relationship.

Consider:

```python
x = np.linspace(0, 10, 100)
y = np.sin(x)
z = np.cos(x)
```

Each observation is approximately:

```text
(x, sin(x), cos(x))
```

Plot it:

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x)
z = np.cos(x)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z)

ax.set_xlabel('x')
ax.set_ylabel('sin(x)')
ax.set_zlabel('cos(x)')

plt.show()
```

### Why is this better than random data for learning?

Because we know something about the relationship between the variables. We can ask:

> What mathematical relationship generated these points?

That is the beginning of scientific visualization.

**Answer:** This example is better than random data because the relationship is known: for each x-value, y is its sine and z is its cosine. Students can predict and verify the shape rather than trying to interpret unrelated random points.

## Active Learning Checkpoint 1

Without running the program, answer:

```python
x = np.linspace(0, 2*np.pi, 5)
y = np.sin(x)
z = np.cos(x)
```

1. How many observations are there?
2. What is approximately the first value of `x`?
3. What is approximately the first value of `y`?
4. What is approximately the last value of `x`?
5. Why are `y` and `z` different even though they use the same `x`?

### Possible answers and explanations

The five equally spaced x-values are approximately:

```text
[0, π/2, π, 3π/2, 2π]
```

The corresponding arrays are:

```text
x = [0,       1.571,  3.142,  4.712,  6.283]
y = [0,       1,      0,     -1,      0]
z = [1,       0,     -1,      0,      1]
```

1. **Five observations.** The third argument of `np.linspace(start, stop, num)` is `5`, so NumPy generates five values, including both endpoints.
2. **Approximately 0.** This is the starting value supplied to `np.linspace`.
3. **Approximately 0.** The first x-value is 0, and `sin(0) = 0`.
4. **Approximately 6.283**, which is \(2\pi\). `np.linspace` includes the endpoint by default.
5. **They apply different mathematical functions to the same x-values.** `y` stores the sine of each x-value, while `z` stores its cosine. The input coordinates are shared, but the calculated outputs differ.

The approximate values above are rounded for readability. Small floating-point representation differences are normal.

---

# 5. 3D Line Plots

A 3D line connects observations in sequence.

```python
x = np.linspace(0, 10, 100)
y = np.sin(x)
z = np.cos(x)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z)

ax.set_xlabel('x')
ax.set_ylabel('sin(x)')
ax.set_zlabel('cos(x)')

plt.show()
```

Compare:

```python
ax.scatter(x, y, z)
```

with:

```python
ax.plot(x, y, z)
```

**Scatter plot:** displays individual observations as points.

**Line plot:** connects ordered observations as a path.

Choosing between them is a data/design decision, not just a syntax decision.

## Active Learning Checkpoint 2

Suppose you have measurements of 100 stars.

- Would you automatically connect the stars with `ax.plot(...)`? Why or why not?
- Now suppose you have 100 sequential measurements of the position of a moving object. Would a line plot make more sense? Explain.

### Possible answers and explanations

**1. Measurements of 100 stars:** No, not automatically. If each star is an independent object and the observations have no meaningful sequence, a scatter plot is usually more appropriate. Connecting the points would imply an ordered path or relationship between one star and the next that may not exist in the data. A 3D scatter plot can show the stars' positions without suggesting that they form a continuous trajectory.

**2. Sequential positions of a moving object:** Yes, a line plot usually makes more sense. The measurements are ordered in time, and connecting consecutive positions communicates the path followed by the object. The order of the observations matters.

**Important qualification:** The choice depends on what the data represents and what relationship the graph is intended to communicate. A scatter plot can still be useful for sequential data when the goal is to show individual measurements without emphasizing a path. A line plot should not be used merely because it is available; the connection between observations must have meaning.

---

# 6. From a Static Graph to an Animation

A static graph displays one state of the data.

An animation displays a sequence of states. It can reveal how a value, a line, or an object changes over a series of frames.

Matplotlib provides:

```python
FuncAnimation
```

Import it with:

```python
from matplotlib.animation import FuncAnimation
```

The basic idea is:

```text
frame 0 → display state 0
frame 1 → display state 1
frame 2 → display state 2
frame 3 → display state 3
...
```

An animation is not a separate graph for every frame. In the examples in this lecture, we create a graphical object once and update its data repeatedly.

## What is a frame?

A **frame** is one state or one step in the animation.

For example, imagine a line that gradually reveals 100 measurements:

- frame 0 displays the first measurement;
- frame 1 displays the first two measurements;
- frame 2 displays the first three measurements;
- later frames reveal more measurements.

The frame index tells the update function how much of the data to display.

---

# 7. The Animation Building Blocks

Before writing the complete animation, understand its main components.

| Component | Purpose |
|---|---|
| Data arrays | Store the x- and y-values to visualize |
| Figure and axes | Provide the drawing area |
| Artist | The graphical object, such as a line, that will change |
| `init()` | Establishes the initial state of the animated artist |
| `update(frame)` | Changes the artist for the current frame |
| `FuncAnimation` | Calls the update function for the requested frames |
| `ani.save()` | Encodes the animation into a file when a suitable writer is available |

## 7.1 The graphical object — an artist

In Matplotlib, a line created by `ax.plot()` is a graphical object (often called an *artist*).

```python
line, = ax.plot([], [])
```

This creates a line with no x- or y-data initially.

Notice the comma after `line`:

```python
line,
```

`ax.plot()` returns a collection of line objects. The comma on the left unpacks the first returned object into the variable `line`.

We keep this object and change its data as the animation progresses.

## 7.2 The initial state — `init()`

An initialization function can reset the line:

```python
def init():
    line.set_data([], [])
    return line,
```

- `set_data([], [])` gives the line empty x- and y-data.
- `return line,` returns a one-element tuple containing the artist.

The animation framework needs to know which artist is being initialized or updated.

## 7.3 The update function

The update function receives the current frame value:

```python
def update(frame):
    line.set_data(
        x[:frame],
        y[:frame]
    )
    return line,
```

The function selects part of the data and updates the existing line.

We will examine the slicing carefully in Section 9.

---

# 8. Build a Sine-Wave Animation Step by Step

We will first animate a simple sine curve. This small example teaches the mechanics before we apply them to a project's DataFrame.

## Step 1 — Import the libraries and prepare data

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)
```

- `x` contains 100 evenly spaced values from 0 to \(2\pi\).
- `y` contains the sine of each corresponding x-value.
- `x[i]` and `y[i]` form one observation.

## Step 2 — Create the figure, axes, and empty line

```python
fig, ax = plt.subplots()

line, = ax.plot([], [])

ax.set_xlim(0, 2*np.pi)
ax.set_ylim(-1, 1)

ax.set_xlabel("x")
ax.set_ylabel("sin(x)")
ax.set_title("Sine Wave Animation")
```

At this point:

- the figure and axes exist;
- the line object exists;
- the line has no data points;
- the axes are already configured to show the complete expected range.

Setting sensible limits before the animation starts prevents the axes from changing unexpectedly as the line grows.

## Step 3 — Write the initialization function

```python
def init():
    line.set_data([], [])
    return line,
```

This resets the line to an empty state.

## Step 4 — Write the update function

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    return line,
```

The current frame determines how many observations are displayed.

We use `frame+1` because the first frame is numbered zero. This makes frame 0 display one observation rather than an empty slice.

## Step 5 — Create the animation

```python
ani = FuncAnimation(
    fig,
    update,
    frames=len(x),
    init_func=init,
    interval=100,
    blit=True
)
```

This tells Matplotlib to call `update()` for each frame.

## Step 6 — Display the animation

```python
plt.show()
```

`plt.show()` displays the animation in a supported interactive environment. It does not, by itself, save an MP4 file.

## Complete sine-wave animation

Put the pieces together:

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

fig, ax = plt.subplots()

line, = ax.plot([], [])

ax.set_xlim(0, 2*np.pi)
ax.set_ylim(-1, 1)

ax.set_xlabel("x")
ax.set_ylabel("sin(x)")
ax.set_title("Sine Wave Animation")

def init():
    line.set_data([], [])
    return line,

def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    return line,

ani = FuncAnimation(
    fig,
    update,
    frames=len(x),
    init_func=init,
    interval=100,
    blit=True
)

plt.show()
```

**Run this example before moving on.** You should see the sine curve being revealed progressively from left to right.

---

# 9. Understand Frames and Slicing

Array slicing is what makes the progressive reveal possible.

Suppose:

```python
x = [10, 20, 30, 40, 50]
y = [ 2,  4,  6,  8, 10]
```

The slice:

```python
x[:3]
```

means: start at index 0 and stop before index 3.

The result is:

```text
[10, 20, 30]
```

The same rule applies to the y-values.

## Trace the first frames

In our sine-wave example, the update function uses:

```python
x[:frame+1]
y[:frame+1]
```

For the small example arrays above:

| Frame | Slice | X-values | Y-values |
|---:|---|---|---|
| 0 | `[:1]` | `[10]` | `[2]` |
| 1 | `[:2]` | `[10, 20]` | `[2, 4]` |
| 2 | `[:3]` | `[10, 20, 30]` | `[2, 4, 6]` |
| 3 | `[:4]` | `[10, 20, 30, 40]` | `[2, 4, 6, 8]` |
| 4 | `[:5]` | `[10, 20, 30, 40, 50]` | `[2, 4, 6, 8, 10]` |

Notice that both arrays always contain the same number of observations.

## Why do we use `frame+1`?

Python list and array indexes start at zero.

If we wrote:

```python
x[:frame]
```

then frame 0 would select:

```python
x[:0]
```

which is an empty sequence.

Using:

```python
x[:frame+1]
```

means:

- frame 0 reveals one observation;
- frame 1 reveals two observations;
- frame 2 reveals three observations.

## Active Learning Checkpoint 3

Given:

```python
values = [5, 10, 15, 20, 25, 30]
```

What is the result of:

1. `values[:1]`
2. `values[:3]`
3. `values[:len(values)]`
4. `values[2:]`

Why is `values[:frame+1]` useful for progressively revealing a graph?

### Possible answers and explanations

1. `values[:1]` produces `[5]`. The slice starts at index 0 and stops before index 1.
2. `values[:3]` produces `[5, 10, 15]`. It selects indexes 0, 1, and 2.
3. `values[:len(values)]` produces `[5, 10, 15, 20, 25, 30]`. Since the list has six elements, this is equivalent to `values[:6]` and selects the entire list.
4. `values[2:]` produces `[15, 20, 25, 30]`. It starts at index 2 and continues to the end because no stop index is supplied.

**Why use `values[:frame+1]` in an animation?**

It selects all values from the beginning through the current frame. Because frame numbering starts at zero, adding one ensures that the first frame contains one value:

| `frame` | Expression | Result |
|---:|---|---|
| 0 | `values[:1]` | `[5]` |
| 1 | `values[:2]` | `[5, 10]` |
| 2 | `values[:3]` | `[5, 10, 15]` |
| 3 | `values[:4]` | `[5, 10, 15, 20]` |

This creates a cumulative reveal: each frame retains the earlier values and adds the next one. When used for a line graph, the line progressively grows as more observations are displayed.

---

# 10. Connect the Parts with FuncAnimation

The general form is:

```python
ani = FuncAnimation(
    fig,
    update,
    frames=...,
    init_func=init,
    interval=...,
    blit=True
)
```

| Argument | Meaning |
|---|---|
| `fig` | The figure being animated |
| `update` | Function called for each frame |
| `frames` | The frame values or number of frames |
| `init_func` | Optional function that establishes the initial state |
| `interval` | Delay between frames in interactive playback, in milliseconds |
| `blit` | Whether Matplotlib should redraw only the changed artists when supported |

For example:

```python
frames=len(x)
```

requests one frame for every item in `x`.

If `len(x)` is 100, the frame values are 0 through 99.

## What does `interval=100` mean?

It requests a 100 millisecond delay between frames during interactive playback.

It is not the same as the frame rate used when exporting a video. The MP4 writer has its own `fps` setting, which we will use in Section 12.

## What does `blit=True` mean?

Blitting is a rendering optimization. Matplotlib attempts to redraw only the artists that changed rather than the entire figure.

It can improve performance for simple animations. It is not a fix for incorrect data or update logic. If blitting causes compatibility problems in a particular environment, try `blit=False` as a diagnostic step.

## What does `return line,` mean?

The comma creates a one-element tuple:

```python
return (line,)
```

The animation framework receives the artist that was changed. This is especially relevant when using blitting.

---

# 11. Debugging Animation Logic

When an animation does not look right, debug it in a deliberate order.

## 11.1 Check whether the update function is called

Temporarily add a print statement:

```python
def update(frame):
    print("Animating frame:", frame)

    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )

    return line,
```

If the console displays:

```text
Animating frame: 0
Animating frame: 1
Animating frame: 2
...
```

the callback is being called. The problem may be in the data, artist, axis limits, or rendering—not necessarily in `FuncAnimation`.

Remove or comment out frequent print statements after debugging because they can slow down the animation and clutter the console.

## 11.2 A deliberate slicing bug

Consider:

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[frame:]
    )
    return line,
```

For `frame = 2`:

```python
x[:3]
```

selects the first three x-values, while:

```python
y[2:]
```

selects the y-values from index 2 to the end.

These arrays generally have different lengths and do not represent matching observations.

The intended cumulative version is:

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    return line,
```

## 11.3 Another deliberate bug

Find the problem:

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+2]
    )
    return line,
```

The x- and y-slices do not select the same number of observations. Correct the second slice.

**Correction:**

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    return line,
```

The second slice must also end at `frame+1`. Both arrays then contain the same number of observations, and their values remain paired by index. For `frame = 0`, each slice contains one value; for `frame = 1`, each contains two values, and so on.

## 11.4 Systematic debugging checklist

When an animation fails, ask:

1. Does the data exist?
2. Are the x- and y-arrays the expected lengths?
3. Is the update function being called?
4. Is the frame value in the expected range?
5. Are the x- and y-slices aligned?
6. Is the graphical object being updated?
7. Are the axis limits appropriate?
8. Does the animation display with `blit=False`?
9. Is the issue related to the display environment or video writer?

Do not randomly rewrite the program. Narrow down the problem one step at a time.

### What each debugging question means

1. **Does the data exist?** Check that the arrays or DataFrame columns were created, are not empty, and contain the expected values.
2. **Are the x- and y-arrays the expected lengths?** Print `len(x_values)` and `len(y_values)`. For a line, the two coordinate arrays must have matching lengths.
3. **Is the update function being called?** Temporarily print the frame number inside `update(frame)` to confirm that Matplotlib is invoking it.
4. **Is the frame value in the expected range?** For `frames=len(x)`, valid integer frame values are `0` through `len(x)-1`.
5. **Are the x- and y-slices aligned?** Use matching slice boundaries, such as `x[:frame+1]` and `y[:frame+1]`, so paired coordinates refer to the same observations.
6. **Is the graphical object being updated?** Confirm that `line.set_data(...)` (or the appropriate artist update method) is called on the artist created for the animation.
7. **Are the axis limits appropriate?** The data must fall within the displayed x- and y-axis limits. Set limits that include all intended observations.
8. **Does the animation display with `blit=False`?** If it works only with `blit=False`, the issue may involve blitting support or the artist-return behavior in that environment.
9. **Is the issue related to the display environment or video writer?** Separate interactive display problems from export problems. For MP4 export, inspect the FFmpeg installation, writer configuration, output path, permissions, and full exception message.

---

# 12. Saving an Animation as MP4

Displaying an animation and saving an animation are two different tasks.

```python
plt.show()
```

displays the animation in a supported interactive environment.

```python
ani.save(...)
```

encodes and saves the animation to a file.

## 12.1 Save an MP4 with FFmpeg

Matplotlib can use FFmpeg as a video writer:

```python
ani.save(
    "sine_wave_animation.mp4",
    writer="ffmpeg",
    fps=10
)
```

- The first argument is the output filename.
- `writer="ffmpeg"` selects FFmpeg to encode the video.
- `fps=10` requests ten video frames per second.

FFmpeg must be installed and available to the Python environment. Installing a Python package alone does not necessarily install the FFmpeg executable.

## 12.2 Understand playback interval versus video FPS

These settings serve different purposes:

```python
ani = FuncAnimation(
    fig,
    update,
    frames=len(x),
    interval=100
)
```

and:

```python
ani.save(
    "sine_wave_animation.mp4",
    writer="ffmpeg",
    fps=10
)
```

- `interval=100` is the requested delay between frames during interactive playback.
- `fps=10` is the frame rate requested for the saved MP4.

Do not assume that changing one automatically changes the other.

## 12.3 Verify the output

After saving:

1. Confirm that the MP4 file exists in the expected folder.
2. Open the file in a video player.
3. Check that the animation starts correctly.
4. Check that the final frame is present.
5. Confirm that the visual sequence represents the intended data.

A program reaching its final line does not prove that the video was saved successfully. Check the file itself.

## 12.4 Handle an FFmpeg error

A simple error-handling pattern is:

```python
try:
    ani.save(
        "sine_wave_animation.mp4",
        writer="ffmpeg",
        fps=10
    )
    print("MP4 saved successfully.")
except Exception as e:
    print("MP4 could not be saved:", e)
```

The message is useful for diagnosing a problem, but you must still verify that the output file exists and plays.

If FFmpeg is unavailable, install it and make sure it is accessible from the environment running Python. If you cannot install it in your environment, demonstrate the animation interactively and arrange the MP4 export with your instructor.

---

# 13. Extending the Idea to 3D Motion

The same frame/update idea can be applied to a 3D line.

Consider a moving particle:

\[
x(t)=\cos(t)
\]

\[
y(t)=\sin(t)
\]

\[
z(t)=t
\]

Create the data:

```python
t = np.linspace(0, 10, 200)

x = np.cos(t)
y = np.sin(t)
z = t
```

Create a 3D line:

```python
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

line, = ax.plot([], [])

ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_zlim(0, 10)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
```

For a 3D line, update all three coordinates with the 3D line method:

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    line.set_3d_properties(
        z[:frame+1]
    )
    return line,
```

Then connect it to `FuncAnimation`:

```python
ani = FuncAnimation(
    fig,
    update,
    frames=len(t),
    interval=50,
    blit=False
)

plt.show()
```

The conceptual model is unchanged:

```text
frame
  ↓
select data up to this frame
  ↓
update the existing graphical object
  ↓
display the new state
```

The difference is that a 3D line must update its x-, y-, and z-coordinates.

---

# 14. Apply the Workflow to the Water Quality LIA

Now that you understand the theory and have built a small animation, apply the same concepts to the Phase 3 requirements of the Water Quality Analyzer & Visualizer.

Project resources:

- [P04 Water Quality sample solution folder](https://github.com/azharhanif/My-Programming/tree/main/LEA%20Final%20Projects/SmapleProjectSolution/P04_Water_Quality)
- [Sample `project.py`](https://github.com/azharhanif/My-Programming/blob/main/LEA%20Final%20Projects/SmapleProjectSolution/P04_Water_Quality/project.py)
- [Student handout](https://github.com/azharhanif/My-Programming/blob/main/LEA%20Final%20Projects/SmapleProjectSolution/P04_Water_Quality/STUDENT_HANDOUT.md)

The LIA handout requires one MP4 animation using the Lecture 11 `FuncAnimation` workflow. The sample solution animates nitrate progression.

## 14.1 Understand the data passed to the visualization function

The sample project calls:

```python
df = load_clean()
d, summary, anomalies = analyze(df)
visualize(d)
```

The `visualize(d)` function receives the analyzed DataFrame. It is not reading a new CSV just for the animation.

The animation uses the `Nitrate_mg_L` column from this DataFrame.

## 14.2 Sort the observations by date

The sample code begins the animation section with:

```python
q = d.sort_values("Date")
```

This ensures that the observations are revealed in chronological order.

Notice that `q` is a sorted DataFrame. The animation will use:

```python
q.Nitrate_mg_L
```

for its y-values.

## 14.3 Create the figure and an empty line

The sample uses:

```python
fig, ax = plt.subplots()
line, = ax.plot([], [], label="Nitrate")
```

This is the same pattern you learned in the sine-wave example:

- create a figure and axes;
- create an empty line;
- retain the line object so that the update function can change it.

## 14.4 Configure the axes

The sample uses:

```python
ax.set_xlim(0, max(1, len(q)-1))
ax.set_ylim(0, float(q.Nitrate_mg_L.max())*1.1)

ax.set(
    xlabel="Observation",
    ylabel="Nitrate (mg/L)",
    title="Nitrate Progression"
)
```

The x-axis is the observation position in the sorted sequence, not the calendar date itself.

The y-axis is nitrate concentration in mg/L. The upper limit is set to 110% of the maximum nitrate value to leave some visual space above the highest observation.

## 14.5 Understand the LIA update function

Here is the exact update logic used by the sample:

```python
def update(i):
    line.set_data(
        np.arange(i+1),
        q.Nitrate_mg_L.iloc[:i+1]
    )
    return line,
```

Compare it with the sine-wave example:

```python
def update(frame):
    line.set_data(
        x[:frame+1],
        y[:frame+1]
    )
    return line,
```

The structure is the same. Only the source of the data is different.

| Sine-wave example | Water Quality LIA |
|---|---|
| `x[:frame+1]` | `np.arange(i+1)` |
| `y[:frame+1]` | `q.Nitrate_mg_L.iloc[:i+1]` |
| Generated NumPy data | Analyzed Pandas DataFrame |
| Mathematical sine values | Measured nitrate values |

### What does `np.arange(i+1)` do?

It creates observation positions from zero through the current frame.

For example:

```python
i = 2
np.arange(i+1)
```

produces:

```text
[0, 1, 2]
```

### What does `iloc[:i+1]` do?

It selects the nitrate readings from the first row through the current row in the sorted DataFrame.

For example, if the sorted nitrate values are:

```text
[4.2, 5.1, 4.8, 6.0, ...]
```

the first frames use:

| Frame `i` | X-values | Nitrate values |
|---:|---|---|
| 0 | `[0]` | `[4.2]` |
| 1 | `[0, 1]` | `[4.2, 5.1]` |
| 2 | `[0, 1, 2]` | `[4.2, 5.1, 4.8]` |
| 3 | `[0, 1, 2, 3]` | `[4.2, 5.1, 4.8, 6.0]` |

These values are illustrative. Your project must use the actual values in its DataFrame.

The two arrays have matching lengths because both represent observations from position zero through position `i`.

## 14.6 Create the LIA animation

The sample calls:

```python
ani = FuncAnimation(
    fig,
    update,
    frames=len(q),
    interval=300,
    blit=True
)
```

| Argument | Meaning in the LIA |
|---|---|
| `fig` | Figure containing the nitrate line |
| `update` | Function that updates the line for each frame |
| `frames=len(q)` | One frame for every row in the sorted DataFrame |
| `interval=300` | Requested 300 millisecond delay during interactive playback |
| `blit=True` | Requests redraw optimization for the changed line when supported |

If `q` contains 40 records, the animation requests frame values 0 through 39.

## 14.7 Save the LIA MP4

The sample saves the video using:

```python
ani.save(
    OUT/"nitrate_animation.mp4",
    writer="ffmpeg",
    fps=3
)
```

Earlier, the project defines its output folder:

```python
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)
```

The intended output file is:

```text
outputs/nitrate_animation.mp4
```

The save arguments mean:

- `OUT/"nitrate_animation.mp4"` constructs the path inside the project output folder;
- `writer="ffmpeg"` selects FFmpeg to encode the MP4;
- `fps=3` requests three frames per second in the exported video.

Remember: the sample's `interval=300` is the interactive playback delay, while `fps=3` is the export frame rate.

## 14.8 Understand the sample's error handling

The sample wraps the save operation:

```python
try:
    ani.save(
        OUT/"nitrate_animation.mp4",
        writer="ffmpeg",
        fps=3
    )
except Exception as e:
    print("MP4 not saved; install FFmpeg:", e)
```

If saving fails, the program prints an error message. It does not create a successful MP4 merely because the exception was caught.

After running the project, verify the file:

```text
P04_Water_Quality/
├── project.py
├── data/
└── outputs/
    └── nitrate_animation.mp4
```

Open the MP4 in a video player and check that the line progresses to the final observation.

## 14.9 Explain what the LIA animation does—and does not—show

**It shows:**

- nitrate measurements from the analyzed water-sample records;
- records sorted by date before animation;
- observations progressively revealed in sequence;
- nitrate concentration on the vertical axis, measured in mg/L.

**It does not, by itself, show:**

- a prediction of future nitrate concentration;
- continuous measurements between recorded samples;
- the physical movement of water;
- proof that a site is safe or unsafe;
- a regulatory water-quality classification.

The project's health score is a classroom index, not a regulatory standard. Do not turn a visual pattern or the simplified score into a public-health or regulatory conclusion.

### Model explanation for a project presentation

> "We first sort the analyzed water-sample records by date. The animation creates an empty line and uses FuncAnimation to call update for each frame. In each frame, iloc selects all nitrate readings from the first record up to the current record, and set_data updates the existing line. Matplotlib uses FFmpeg to save the frames as nitrate_animation.mp4. The video progressively reveals the measured nitrate observations; it does not forecast future values."

Use your own words. Each team member should be able to point to the relevant code and explain it.

---

# 15. Student Practice and Presentation Preparation

Complete these activities before implementing the MP4 portion of your own LIA.

## Practice A — Explain the sine-wave animation

Without reading the lecture aloud, explain:

1. What data is stored in `x` and `y`?
2. What does `line, = ax.plot([], [])` create?
3. Why does `init()` set empty data?
4. What does the `frame` parameter represent?
5. Why does the update function use `frame+1`?
6. What does `line.set_data()` change?
7. Why does the function return `line,`?
8. What does `frames=len(x)` request?

### Practice A — Model answers

1. `x` stores the horizontal coordinates generated for the graph; `y` stores the corresponding sine values, usually created with `np.sin(x)`.
2. `line, = ax.plot([], [])` creates a Line2D artist with initially empty x- and y-data. The trailing comma unpacks the one-element list returned by `plot`.
3. `init()` clears the line so the animation begins with no plotted observations.
4. `frame` identifies the current animation frame. In the common `frames=len(x)` pattern, it takes values from `0` through `len(x)-1`.
5. `frame+1` is used because slicing excludes its stop index and frame numbering begins at zero. It includes the current observation.
6. `line.set_data()` replaces the line artist's x- and y-coordinate data for the current frame.
7. `return line,` returns the changed artist in a one-element tuple. `FuncAnimation` uses the returned artist when managing/redrawing the animation, particularly with blitting.
8. `frames=len(x)` requests one frame per x-value. If `len(x)` is 100, the frame values are 0 through 99.

## Practice B — Trace the LIA animation

Open the sample `project.py` and explain:

1. Which DataFrame is passed to `visualize(d)`?
2. Why does the code create `q = d.sort_values("Date")`?
3. Which DataFrame column supplies the y-values?
4. Does the animation use actual dates as x-values, or observation positions?
5. What does `np.arange(i+1)` generate?
6. What does `q.Nitrate_mg_L.iloc[:i+1]` select?
7. Why do the x- and y-arrays have matching lengths?
8. What would happen if the code used `iloc[i:]` instead?
9. Why does `frames=len(q)` make sense here?
10. What does `fps=3` control?

### Practice B — Model answers

1. `visualize(d)` receives the DataFrame passed by the main program when it calls `visualize(...)`. In the sample project, this is the DataFrame containing the analyzed water-quality records.
2. `q = d.sort_values("Date")` creates a date-sorted DataFrame so the animation reveals measurements in chronological order. Without sorting, the plotted sequence would follow the existing row order.
3. The y-values come from the `Nitrate_mg_L` column.
4. The x-values are observation positions (`0, 1, 2, ...`), not actual dates. The date column determines the order after sorting.
5. `np.arange(i+1)` creates the integer positions from zero through `i`, inclusive. For `i = 2`, it returns `[0, 1, 2]`.
6. `q.Nitrate_mg_L.iloc[:i+1]` selects the nitrate readings from row position zero through row position `i`, inclusive.
7. Both arrays use the same stop expression, `i+1`, so they contain the same number of observations. Their elements at each index refer to the same record.
8. `iloc[i:]` selects the current row and all later rows, not the observations from the beginning through the current row. It therefore does not create a progressively growing history and will generally have a different length from `np.arange(i+1)`.
9. `frames=len(q)` requests one frame for each row in the sorted DataFrame. Each frame can reveal one additional observation.
10. `fps=3` sets the exported MP4 to three frames per second. It controls video playback rate; it is distinct from `interval`, which controls the delay between frames in interactive playback.

## Practice C — Predict before changing code

**1. Use fewer frames**

Temporarily change:

```python
frames=len(q)
```

to:

```python
frames=min(10, len(q))
```

What portion of the sorted observations will appear? This is a debugging experiment, not the final project implementation.

**Answer:** At most the first 10 frames are generated, so the animation reveals the first 10 observations in the date-sorted DataFrame (or all observations if `q` contains fewer than 10 rows). It does not show the entire dataset when there are more than 10 rows.

**2. Animate a different measurement**

The current animation uses:

```python
q.Nitrate_mg_L.iloc[:i+1]
```

Identify what must change to animate dissolved oxygen instead. Update the y-axis label and title as well.

**Answer:** Replace the nitrate column selection with the actual dissolved-oxygen column name in the DataFrame. For example, if the column is named `Dissolved_Oxygen_mg_L`, use:

```python
line.set_data(
    np.arange(i+1),
    q.Dissolved_Oxygen_mg_L.iloc[:i+1]
)
```

Also change the y-axis label to `Dissolved oxygen (mg/L)` and change the title to something such as `Dissolved Oxygen Progression`. The column name shown here is an example; use the exact column name in your own dataset.

**3. Find the indexing bug**

A student writes:

```python
line.set_data(
    np.arange(i+1),
    q.Nitrate_mg_L.iloc[i:]
)
```

Explain why this is wrong for a progressively growing line. The x-array contains the first `i+1` positions, while the y-array starts at position `i` and continues to the end. They generally have different lengths and do not describe matching observations.

The cumulative selection should be:

```python
q.Nitrate_mg_L.iloc[:i+1]
```

**4. Diagnose an MP4 export problem**

If the console prints:

```text
MP4 not saved; install FFmpeg: ...
```

What failed? What should you inspect or install? Why is it incorrect to claim that the MP4 deliverable is complete?

**Model answer:** The MP4 export failed. First inspect the full exception message and confirm that FFmpeg is installed and available on the system path (or configure a valid writer executable). Also check that the output folder exists and that the program has permission to write to it. After fixing the problem, run the export again and verify that the MP4 file was actually created, has a non-zero file size, and plays. It is incorrect to claim completion merely because the Python code attempted `ani.save(...)`; the deliverable is the successfully generated and playable video file.

## Practice D — Suggested LIA demonstration

Each team member should be able to demonstrate the following:

1. Open `project.py` and locate `visualize(d)`.
2. Explain `q = d.sort_values("Date")`.
3. Explain the creation of the figure, axes, and empty line.
4. Trace `update(i)` and explain both data selections.
5. Explain `FuncAnimation`, including `frames`, `interval`, and `blit`.
6. Explain the FFmpeg save call and the `fps` argument.
7. Open the generated MP4 and explain what it communicates.
8. State at least one limitation of the animation.

## Final self-check

Before submitting or presenting your LIA animation, make sure you can answer **yes** to all of these:

- [ ] I can identify the DataFrame and column used by my animation.
- [ ] I can explain why the data is sorted, if chronological order matters.
- [ ] I can explain what the frame index represents.
- [ ] I can explain the slicing used to select data for each frame.
- [ ] I can explain why the x- and y-values have matching lengths.
- [ ] I can explain how the existing graphical object is updated.
- [ ] I can explain why the update function returns the artist.
- [ ] I can explain the arguments passed to `FuncAnimation`.
- [ ] I can distinguish interactive `interval` from exported video `fps`.
- [ ] I can explain the role of FFmpeg.
- [ ] I have opened and checked the actual MP4 file.
- [ ] I can explain what the video shows and what it does not prove.

---

# Key Takeaways

The important lesson of this lecture is not memorizing:

```python
ax.scatter(...)
```

or:

```python
FuncAnimation(...)
```

The deeper model is:

```text
Scientific question
        ↓
Data
        ↓
Check the data
        ↓
Choose visualization
        ↓
Create graphical object
        ↓
Display / animate
        ↓
Inspect result
        ↓
Debug
        ↓
Interpret
```

For 3D visualization:

```text
(x, y, z)
```

represents a three-dimensional observation.

For animation:

```text
frame
   ↓
update(frame)
   ↓
new graphical state
```

represents change over time.

For MP4 export:

```text
Matplotlib animation
        ↓
FFmpeg video writer
        ↓
MP4 file
        ↓
Open and verify the video
```

And for scientific programming:

> **A visualization is not the conclusion. It is a tool for helping us inspect and communicate the data.**
