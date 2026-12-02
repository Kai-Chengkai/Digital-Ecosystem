# Living Pulse: A Digital Ecosystem

## Introduction
Living Pulse is a simple digital ecosystem made with Python. I use a simulated signal to represent environmental resources. The signal changes the growth rules of cells in a 40 by 40 grid. I want to explore how simple rules and changing resources can create different patterns. Users can also change the resource level with the keyboard and observe how the cells respond.

## Background
My project is based on Conway's Game of Life, which was introduced in 1970. It uses simple rules to decide if a cell lives or dies. These simple rules can create many different and unexpected patterns (Gardner, 1970).

I also looked at HighLife. It is similar to the Game of Life, but a dead cell can become alive when it has three or six living neighbours (LifeWiki, n.d.).

In my project, I use a simulated signal to represent environmental resources. When resources are low, I use the Game of Life rules. When resources are high, I use the HighLife rules.

I use a moving average to reduce noise in the signal. This helps the system change between the two rules more smoothly.

I wanted to see whether more resources would lead to more living cells. This is a simple digital ecosystem, not a simulation of a real ecosystem.


## Implementation

### System architecture

The project has two main classes: Signal and World.
The Signal class creates and processes the input signal.
The World class controls the behaviour of the cells.
Matplotlib is used to show the results.

```mermaid
graph TD
 A[Simulated sensor] --> B[Moving average]
 B --> C[Rule selection]
 F[Keyboard input] --> C
 C --> D[World class]
 D --> E[Matplotlib display]
```

### Signal processing

I use a sine wave to simulate changes in environmental
resources. Random noise makes the signal less regular.
The signal is limited to a range between 0 and 1.

```python
elapsed = time.monotonic() - self.start
raw = 0.5 + 0.4 * math.sin(elapsed * 0.5) + random.uniform(-0.1, 0.1)
raw = max(0, min(1, raw))
```

I use a moving average to reduce noise. The program
keeps up to five recent readings and calculates
their average.

```python
self.readings.append(raw)
if len(self.readings) > 5:
    self.readings.pop(0)

return sum(self.readings) / len(self.readings)
```

This makes the resource signal smoother.

### Cellular automata

The World class creates a 40 by 40 grid.
Each cell has two possible states:

- 0: Dead cell
- 1: Living cell

At the beginning, each cell has a 30% chance
of being alive.

```python
for y in range(size):
    row = []
    for x in range(size):
        row.append(int(random.random() < 0.3))
    self.grid.append(row)
```

Each cell has eight neighbours. I use nested loops
to count the living neighbours. The edges of the
grid are connected using the modulo operator.

```python
def neighbours(self, x, y):
    count = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            count += self.grid[(y + dy) % self.size][(x + dx) % self.size]
    return count
```

The program uses two different rules:

| Rule | Birth | Survival |
|---|---|---|
| Game of Life (B3/S23) | 3 neighbours | 2 or 3 neighbours |
| HighLife (B36/S23) | 3 or 6 neighbours | 2 or 3 neighbours |

The program creates a new grid before replacing
the old grid. This means all cells are updated
at the same time.

```python
if self.grid[y][x] == 1:
    row.append(int(count in [2, 3]))
else:
    row.append(int(count in birth))
```

### Interface design

I use the processed signal to control the birth
rules of the cells. The threshold is 0.5.

```python
if signal < 0.5:
    birth = [3]
else:
    birth = [3, 6]
```

When resources are low, the system uses the Game
of Life rules. When resources are high, the system
uses the HighLife rules.

For the visual design, I use a dark green background
and two different shades of green for living cells.

```python
low = ListedColormap(['#08130d', '#609a76'])
high = ListedColormap(['#08130d', '#b6ed9a'])
```

The cells become brighter when resources are high.
A resource bar shows the current signal level.

```python
bar.set_width(strength)
```

The interface also shows the generation, number of
living cells, population percentage and active rule.

I chose this visual style to make the connection
between environmental resources and cell behaviour
easier to see.


### Keyboard interaction

The program starts in automatic mode. I added keyboard controls so users can change the resource level directly.

| Key | Function |
|---|---|
| Up arrow | Increase resources by 10 percentage points |
| Down arrow | Decrease resources by 10 percentage points |
| Space | Pause or continue |
| R | Reset the grid |
| A | Return to automatic mode |

When the user presses the up or down arrow, the program switches to manual mode. The resource level stays between 0 and 1.

I use `mpl_connect()` to receive keyboard input.

```python
fig.canvas.mpl_connect('key_press_event', on_key)
```

The interface shows whether the program is in automatic or manual mode. It also shows whether the program is running or paused.

This allows users to change the environment and observe how the cells respond.

## Results

I ran the program and recorded three different
states of the digital ecosystem.

| Generation | Resource level | Living cells | Population | Rule |
|---|---|---|---|---|
| 30 | 80% | 337 | 21.1% | B36/S23 |
| 98 | 91% | 61 | 3.8% | B36/S23 |
| 124 | 22% | 91 | 5.7% | B3/S23 |

### High resources

![High resources](images/high-resources.png)

At generation 30, the resource level was 80%.
There were 337 living cells. The cells were bright
green, and the system used the HighLife rules.

### Low resources

![Low resources](images/low-resources.png)

At generation 124, the resource level was 22%.
There were 91 living cells. The cells were darker,
and the system used the Game of Life rules.

### Further observation

![High resources at a later generation](images/high-resources-later.png)

At generation 98, the resource level was 91%,
but there were only 61 living cells.

This shows that high resources do not always
mean more living cells. The number of cells
also depends on the previous state of the grid.

The program successfully changed the cell
colours, resource bar and birth rules based
on the input signal.

### Interaction test
I tested the keyboard controls. I could increase and decrease the resource level, pause the program, reset the grid and return to automatic mode.

The birth rules and cell colours changed when the resource level crossed the threshold of 0.5.

### Video
[Watch the Living Pulse demo](https://youtu.be/QKXFP_kxY2I)

## Reflection
Before this project, I was not very familiar with Python. I had some problems with file paths and indentation. With help, I learned how to solve these problems.

The first version of my project had a white background. I changed it to dark green because I wanted it to look more like a living environment. I also added a resource bar to show the signal changes.

At first, I thought more resources would lead to more living cells. However, the results were different from what I expected. I found that the previous state of the grid was also important.

My program can show how changes in resources affect cell behaviour, but the signal is simulated. It only uses two growth rules.

Next time, I would like to try a real sensor and test more rules to see what different patterns I can create.


## Running the project
```bash
python -m pip install -r requirements.txt
python src/main.py
```
Close the plot window to stop the program.

## References
Gardner, M. (1970). The fantastic combinations of John
Conway's new solitaire game "life". Scientific American,
223(4), pp. 120–123.
https://doi.org/10.1038/scientificamerican1070-120

LifeWiki (n.d.). HighLife.
Available at: https://conwaylife.com/wiki/HighLife

## AI usage declaration
I used ChatGPT to help me understand the project brief, develop the project idea, solve coding errors. I also used ChatGPT to help structure the README and simplify the English writing.