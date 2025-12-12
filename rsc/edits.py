import re

def edit_svg_y_properties(svg_file, xy, threshold, offset):
    """
    Edit all y properties in an SVG file by adding a constant value
    if the y value is above a threshold.

    Args:
        svg_file: Path to the SVG file
        threshold: Y value threshold
        constant_value: Value to add to y coordinates above threshold
    """
    with open(svg_file, 'r', encoding='utf-8') as f:
        content = f.read()

    def replace_y_value(match):
        attr_name = match.group(1)  # 'y' or 'cy', etc.
        y_value = float(match.group(2))

        if y_value >= threshold:
            y_value += offset

        return f'{attr_name}="{y_value}"'

    # Match y, cy, y1, y2, etc. with numeric values
    if xy == "y":
        pattern = r'((?:y|cy|y1|y2))\s*=\s*"([0-9.]+)"'
    elif xy == "x":
        pattern = r'((?:x|cx|x1|x2))\s*=\s*"([0-9.]+)"'
    # pattern = r'((?:cy?|y[12]))\s*=\s*"([0-9.]+)"'
    modified_content = re.sub(pattern, replace_y_value, content)

    new = False
    if new:
        fp = svg_file.replace(".svg",f"_{xy}+{offset}.svg")
    else:
        fp = svg_file.replace(".svg",f"1.svg")

    with open(fp, 'w', encoding='utf-8') as f:
        f.write(modified_content)

    print(f"SVG file updated: {fp}")


# Example usage:
if __name__ == "__main__":
    edit_svg_y_properties('Embedded-Engineering-skills-map1.svg', xy="y", threshold=1000, offset=50)
