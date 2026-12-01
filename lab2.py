import sys
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 960, 540


def read_points(path):
    points = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2:
                points.append((int(parts[0]), int(parts[1])))
    return points


def draw_points(points, out_path):
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    for x, y in points:
        draw.point((x, HEIGHT - 1 - y), fill="black")
    image.save(out_path)


def main():
    dataset = sys.argv[1] if len(sys.argv) > 1 else "DS4.txt"
    output = sys.argv[2] if len(sys.argv) > 2 else "result.png"
    points = read_points(dataset)
    draw_points(points, output)
    print(f"Зчитано точок: {len(points)}")
    print(f"Зображення {WIDTH}x{HEIGHT} збережено у файл {output}")


if __name__ == "__main__":
    main()
