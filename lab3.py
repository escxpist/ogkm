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


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def save_points(points, path):
    with open(path, "w", encoding="utf-8") as f:
        for x, y in points:
            f.write(f"{x} {y}\n")


def to_canvas(p):
    return (p[0], HEIGHT - 1 - p[1])


def draw_result(points, hull, out_path):
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    for p in points:
        draw.point(to_canvas(p), fill="black")
    for i in range(len(hull)):
        a = to_canvas(hull[i])
        b = to_canvas(hull[(i + 1) % len(hull)])
        draw.line([a, b], fill="blue", width=2)
    image.save(out_path)


def main():
    dataset = sys.argv[1] if len(sys.argv) > 1 else "DS4.txt"
    points = read_points(dataset)
    hull = convex_hull(points)
    save_points(hull, "hull.txt")
    draw_result(points, hull, "result.png")
    print(f"Зчитано точок: {len(points)}")
    print(f"Вершин опуклої оболонки: {len(hull)}")
    print("Опуклу оболонку збережено у файл hull.txt")
    print(f"Зображення {WIDTH}x{HEIGHT} збережено у файл result.png")


if __name__ == "__main__":
    main()
