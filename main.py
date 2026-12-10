
import tkinter as tk
from tkinter import ttk
import math
import time


class WaterSloshDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Surface Slosh Demo")
        self.root.geometry("950x650")
        self.root.configure(bg="#eaf6ff")
        self.root.resizable(False, False)

        self.tilt = 0
        self.amplitude = 0
        self.phase = 0
        self.last_time = time.monotonic()
        self.settling = False
        self.running = True

        self.create_interface()
        self.animate()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="WATER SURFACE SLOSH DEMO",
            font=("Arial", 22, "bold"),
            bg="#eaf6ff",
            fg="#075985"
        )
        title.pack(pady=15)

        subtitle = tk.Label(
            self.root,
            text="Interactive Water Tank Simulation",
            font=("Arial", 11),
            bg="#eaf6ff",
            fg="#475569"
        )
        subtitle.pack()

        self.canvas = tk.Canvas(
            self.root,
            width=850,
            height=390,
            bg="#dff4ff",
            highlightthickness=0
        )
        self.canvas.pack(pady=15)

        self.canvas.create_text(
            425, 25,
            text="WATER TANK",
            font=("Arial", 15, "bold"),
            fill="#075985"
        )

        self.water = self.canvas.create_polygon(
            150, 250, 700, 250, 700, 350, 150, 350,
            fill="#38bdf8",
            outline=""
        )

        self.tank = self.canvas.create_rectangle(
            145, 100, 705, 355,
            outline="#164e63",
            width=7
        )

        self.canvas.create_line(
            150, 350, 700, 350,
            fill="#164e63",
            width=5
        )

        self.canvas.create_text(
            425, 375,
            text="Water movement is simulated visually",
            font=("Arial", 10),
            fill="#075985"
        )

        controls = tk.Frame(self.root, bg="#eaf6ff")
        controls.pack(pady=5)

        tk.Label(
            controls,
            text="Tank Tilt:",
            font=("Arial", 12, "bold"),
            bg="#eaf6ff"
        ).grid(row=0, column=0, padx=10)

        self.tilt_slider = ttk.Scale(
            controls,
            from_=-20,
            to=20,
            orient="horizontal",
            length=350,
            command=self.change_tilt
        )
        self.tilt_slider.grid(row=0, column=1, padx=10)

        self.tilt_label = tk.Label(
            controls,
            text="0°",
            font=("Arial", 12, "bold"),
            bg="#eaf6ff",
            fg="#075985",
            width=6
        )
        self.tilt_label.grid(row=0, column=2)

        buttons = tk.Frame(self.root, bg="#eaf6ff")
        buttons.pack(pady=15)

        tk.Button(
            buttons,
            text="Settle Water",
            font=("Arial", 11, "bold"),
            bg="#0284c7",
            fg="white",
            width=15,
            command=self.settle_water
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            buttons,
            text="Reset",
            font=("Arial", 11, "bold"),
            bg="#0f766e",
            fg="white",
            width=15,
            command=self.reset
        ).grid(row=0, column=1, padx=10)

        self.status = tk.Label(
            self.root,
            text="Status: Water simulation running",
            font=("Arial", 11, "bold"),
            bg="#eaf6ff",
            fg="#0369a1"
        )
        self.status.pack(pady=5)

    def change_tilt(self, value):
        self.tilt = float(value)
        self.amplitude = max(self.amplitude, 5)
        self.settling = False
        self.tilt_label.config(text=f"{self.tilt:.0f}°")
        self.status.config(text="Status: Tank tilt adjusted")

    def settle_water(self):
        self.settling = True
        self.status.config(text="Status: Water is settling")

    def reset(self):
        self.tilt_slider.set(0)
        self.tilt = 0
        self.amplitude = 0
        self.phase = 0
        self.settling = False
        self.tilt_label.config(text="0°")
        self.status.config(text="Status: Simulation reset")

    def animate(self):
        now = time.monotonic()
        dt = min(now - self.last_time, 0.05)
        self.last_time = now

        if self.settling:
            self.amplitude *= math.exp(-2.0 * dt)
            if self.amplitude < 0.5:
                self.amplitude = 0
                self.settling = False
                self.status.config(text="Status: Water settled")

        else:
            target = abs(self.tilt) * 0.65
            self.amplitude += (target - self.amplitude) * min(1, dt * 2)

        self.phase += dt * 4

        left = 150
        right = 700
        center_y = 245

        slope = self.tilt * 1.7

        points = []
        for x in range(left, right + 1, 10):
            distance = x - left
            y = (
                center_y
                + distance * slope / (right - left)
                + self.amplitude * math.sin(
                    distance / 55 + self.phase
                )
            )
            points.extend([x, y])

        polygon = points + [right, 350, left, 350]

        self.canvas.coords(self.water, *polygon)

        self.root.after(30, self.animate)

    def close(self):
        self.running = False
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = WaterSloshDemo(root)
    root.protocol("WM_DELETE_WINDOW", app.close)
    root.mainloop()
