import tkinter as tk
from PIL import Image, ImageDraw, ImageTk


# ---------- your staircase code (unchanged logic) ----------

def draw_staircase(draw, n, size, color, toggle, direction):
    step_length = 2
    step_width = 1

    y_start = 0
    x_start = size

    if direction and toggle:
        x_start = size - step_length

    n -= 1
    right_offset = n
    left_offset = n

    if direction:
        x = x_start - right_offset
        y = y_start
        while x <= 2 * size and y <= size:
            if toggle:
                draw.line([(x, y), (x + step_length, y)],
                          fill=color, width=step_width)
                x += step_length
            else:
                draw.line([(x, y), (x, y + step_length)],
                          fill=color, width=step_width)
                y += step_length
            toggle = not toggle
    else:
        x = x_start + left_offset
        y = y_start
        while x >= 0 and y <= size:
            if toggle:
                draw.line([(x, y), (x - step_length, y)],
                          fill=color, width=step_width)
                x -= step_length
            else:
                draw.line([(x, y), (x, y + step_length)],
                          fill=color, width=step_width)
                y += step_length
            toggle = not toggle


def generate_image(n, toggle, size=100, scale=4):
    img = Image.new("RGB", (2 * size, size), "white")
    draw = ImageDraw.Draw(img)

    draw_staircase(draw, n=n, size=size,
                   color=(220, 60, 60), toggle=toggle, direction=True)
    draw_staircase(draw, n=n, size=size,
                   color=(50, 100, 220), toggle=toggle, direction=False)

    if scale != 1:
        img = img.resize(
            (img.width * scale, img.height * scale),
            resample=Image.NEAREST   # <- critical
        )

    return img



# ---------- GUI ----------

class StaircaseGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Diagonal Staircase Explorer")

        self.size = 100
        self.n = 3

        # images
        self.img_true_label = tk.Label(root)
        self.img_false_label = tk.Label(root)

        self.img_true_label.grid(row=0, column=0, padx=10, pady=10)
        self.img_false_label.grid(row=0, column=1, padx=10, pady=10)

        # controls
        controls = tk.Frame(root)
        controls.grid(row=1, column=0, columnspan=2, pady=10)

        self.n_label = tk.Label(controls, text=f"N = {self.n}", font=("Arial", 14))
        self.n_label.pack(side=tk.LEFT, padx=10)

        tk.Button(controls, text="−", width=4,
                  command=self.decrease_n).pack(side=tk.LEFT)
        tk.Button(controls, text="+", width=4,
                  command=self.increase_n).pack(side=tk.LEFT)

        self.update_images()

    def update_images(self):
        img_true = generate_image(self.n, toggle=True, size=self.size)
        img_false = generate_image(self.n, toggle=False, size=self.size)

        self.tk_img_true = ImageTk.PhotoImage(img_true)
        self.tk_img_false = ImageTk.PhotoImage(img_false)

        self.img_true_label.configure(image=self.tk_img_true)
        self.img_false_label.configure(image=self.tk_img_false)

        self.n_label.configure(text=f"N = {self.n}")

    def increase_n(self):
        self.n += 1
        self.update_images()

    def decrease_n(self):
        if self.n > 1:
            self.n -= 1
            self.update_images()


# ---------- run ----------

if __name__ == "__main__":
    root = tk.Tk()
    app = StaircaseGUI(root)
    root.mainloop()
