import math

def main():
    shapes = open("shapes.txt", "r")
    help = open("help.txt", "a")

    line = shapes.readline()
    while line != "":
        line = line.strip().lower()

        if line == "circle":
            raw_radius = shapes.readline().strip()
            try:
                radius = float(raw_radius)
                if not radius.is_integer():
                    raise ValueError(f"{raw_radius} must be an integer")
                radius = int(radius)
                if radius <= 0:
                    raise ValueError("Circle radius must be positive")
            except ValueError as ve:
                help.write("circle\n" + raw_radius + "\nERROR: " + str(ve) + "\n")
                line = shapes.readline()
                continue

            area = math.pi * radius ** 2
            perimeter = 2 * math.pi * radius
            help.write("circle\n" + str(radius) + "\n" + str(area) + "\n" + str(perimeter) + "\n")

        elif line == "rectangle":
            raw_width = shapes.readline().strip()
            raw_height = shapes.readline().strip()
            try:
                width = float(raw_width)
                height = float(raw_height)
                if not width.is_integer():
                    raise ValueError(f"{raw_width} must be an integer")
                if not height.is_integer():
                    raise ValueError(f"{raw_height} must be an integer")

                width = int(width)
                height = int(height)

                if width <= 0 or height <= 0:
                    raise ValueError(f"Rectangle sides must be positive")
            except ValueError as ve:
                help.write("rectangle\n" + raw_width + "\n" + raw_height + "\nERROR: " + str(ve) + "\n")
                line = shapes.readline()
                continue

            area = width * height
            perimeter = (width + height) * 2
            help.write("rectangle\n" + str(width) + "\n" + str(height) + "\n" + str(area) + "\n" + str(perimeter) + "\n")

        elif line == "triangle":
            raw_base = shapes.readline().strip()
            raw_height = shapes.readline().strip()
            try:
                base = float(raw_base)
                height = float(raw_height)

                if not base.is_integer():
                    raise ValueError(f"{raw_base} must be an integer")
                base = int(base)

                if base <= 0:
                    raise ValueError(f"{raw_base} must be positive")
                if height <= 0:
                    raise ValueError(f"{raw_height} must be positive")
            except ValueError as ve:
                help.write("triangle\n" + raw_base + "\n" + raw_height + "\nERROR: " + str(ve) + "\n")
                line = shapes.readline()
                continue
