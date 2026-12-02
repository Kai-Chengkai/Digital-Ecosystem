import math
import random
import time
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


class Signal:
    def __init__(self):
        self.start = time.monotonic()
        self.readings = []

    def read(self):
        # Simulate a changing sensor reading.
        elapsed = time.monotonic() - self.start
        raw = 0.5 + 0.4 * math.sin(elapsed * 0.5) + random.uniform(-0.1, 0.1)
        raw = max(0, min(1, raw))
        self.readings.append(raw)
        if len(self.readings) > 5:
            self.readings.pop(0)
        # Smooth the last five readings.
        return sum(self.readings) / len(self.readings)


class World:
    def __init__(self, size=40):
        self.size = size
        self.grid = []
        for y in range(size):
            row = []
            for x in range(size):
                row.append(int(random.random() < 0.3))
            self.grid.append(row)

    def neighbours(self, x, y):
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                # Wrap around the edges of the grid.
                count += self.grid[(y + dy) % self.size][(x + dx) % self.size]
        return count

    def population(self):
        # Count all living cells.
        return sum(sum(row) for row in self.grid)

    def update(self, signal):
        # Strong signals allow additional births.
        if signal < 0.5:
            birth = [3]
        else:
            birth = [3, 6]
        new_grid = []
        for y in range(self.size):
            row = []
            for x in range(self.size):
                count = self.neighbours(x, y)
                if self.grid[y][x] == 1:
                    row.append(int(count in [2, 3]))
                else:
                    row.append(int(count in birth))
            new_grid.append(row)
        # Replace the grid only after all cells are calculated.
        self.grid = new_grid


def main():
    signal = Signal()
    world = World()
    for keymap in plt.rcParams:
        if keymap.startswith("keymap."):
            plt.rcParams[keymap] = [key for key in plt.rcParams[keymap]
                                    if key.lower() not in ["r", "a", "up", "down", " ", "space"]]
    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 8), facecolor='#101c17')
    fig.subplots_adjust(left=0.12, right=0.88, bottom=0.24, top=0.83)
    fig.canvas.manager.set_window_title('Living Pulse')

    # Set up two colours for different resource conditions.
    low = ListedColormap(['#08130d', '#609a76'])
    high = ListedColormap(['#08130d', '#b6ed9a'])
    image = ax.imshow(world.grid, cmap=low, vmin=0, vmax=1,
                      interpolation='nearest')
    ax.set_axis_off()
    fig.text(0.12, 0.94, 'LIVING PULSE', color='#e1eee3',
             fontsize=25, weight='bold')
    fig.text(0.12, 0.90, 'A DIGITAL ECOSYSTEM', color='#a3c4ad', fontsize=11)

    # Create the resource bar and information labels once.
    bar_ax = fig.add_axes([0.12, 0.145, 0.76, 0.025])
    bar_ax.set_xlim(0, 1)
    bar_ax.set_ylim(-0.5, 0.5)
    bar_ax.barh(0, 1, color='#293c31', height=1)
    bar = bar_ax.barh(0, 0, color='#609a76', height=1)[0]
    bar_ax.set_axis_off()
    resource = fig.text(0.12, 0.185, '', color='#e1eee3', fontsize=12)
    stats = fig.text(0.12, 0.095, '', color='#e1eee3', fontsize=12)
    rule_text = fig.text(0.12, 0.055, '', color='#a3c4ad', fontsize=11)
    generation = 0
    strength = 0.5
    manual = False
    paused = False
    fig.text(0.12, 0.022, 'UP/DOWN: resources   SPACE: pause   R: reset   A: auto',
             color='#a3c4ad', fontsize=9)

    def on_key(event):
        nonlocal strength, manual, paused, world, generation
        key = (event.key or '').lower().replace('shift+', '')
        if key == 'up':
            manual = True
            strength = min(1, round(strength + 0.1, 2))
        elif key == 'down':
            manual = True
            strength = max(0, round(strength - 0.1, 2))
        elif key in [' ', 'space']:
            paused = not paused
        elif key == 'r':
            world = World()
            generation = 0
            paused = True
        elif key == 'a':
            manual = False
            strength = signal.read()

    fig.canvas.mpl_connect('key_press_event', on_key)

    while plt.fignum_exists(fig.number):
        if not paused:
            if not manual:
                strength = signal.read()
            world.update(strength)
            generation += 1
        image.set_data(world.grid)
        alive = world.population()
        density = 100 * alive / (world.size * world.size)

        # Match the cell colour and bar to the active rule.
        if strength < 0.5:
            image.set_cmap(low)
            bar.set_color('#609a76')
            mode = 'Low resources'
            rule = 'B3/S23'
        else:
            image.set_cmap(high)
            bar.set_color('#b6ed9a')
            mode = 'High resources'
            rule = 'B36/S23'

        bar.set_width(strength)
        resource.set_text(f'RESOURCE LEVEL   {strength:.0%}  |  {mode}')
        stats.set_text(f'GEN {generation:03d}     LIVING CELLS {alive}     {density:.1f}%')
        input_mode = 'Manual' if manual else 'Auto'
        status = 'Paused' if paused else 'Running'
        rule_text.set_text(f'ACTIVE RULE   {rule}   |   {input_mode}   |   {status}')
        plt.pause(0.15)


if __name__ == '__main__':
    main()
