from PIL import Image, ImageDraw

def draw_staircase(draw,
            n,
            size,
            color,
            toggle,
            direction,

    ):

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
        while x <= 2*size and y <= size:
            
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



def generate_diagonal_stairs_fixed_canvas(
    n,
    size=100,
    blue=(50, 100, 220),   # blue
    red=(220, 60, 60),  # red
    toggle: bool = True
):
    img = Image.new("RGB", (2*size, size), "white")
    draw = ImageDraw.Draw(img)

    filename = f"diagonal_stairs_n_overlap_{n}_{toggle}.png"

    right, left  = (True, False)

    draw_staircase(draw, n=n, size=size, color=red, toggle=toggle, direction=right)
    draw_staircase(draw, n=n, size=size, color=blue, toggle=toggle, direction=left)


    img.save(filename)
    print(f"Saved {filename}")


n=3

generate_diagonal_stairs_fixed_canvas(n=n)

generate_diagonal_stairs_fixed_canvas(n=n, toggle=False)