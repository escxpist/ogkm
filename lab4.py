import sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 960, 540
COLORS = [
    (255, 205, 210), (200, 230, 201), (187, 222, 251), (255, 249, 196),
    (225, 190, 231), (178, 235, 242), (255, 224, 178), (220, 237, 200),
    (197, 202, 233), (248, 187, 208), (215, 204, 200), (240, 244, 195),
    (179, 229, 252), (255, 236, 179), (209, 196, 233), (207, 216, 220),
]


def read_points(path):
    points = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2:
                points.append((int(parts[0]), int(parts[1])))
    return points


def find_regions(points):
    remaining = set(points)
    regions = []
    while remaining:
        start = remaining.pop()
        queue = deque([start])
        region = [start]
        while queue:
            x, y = queue.popleft()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if (nx, ny) in remaining:
                    remaining.remove((nx, ny))
                    queue.append((nx, ny))
                    region.append((nx, ny))
        regions.append(region)
    return regions


def find_center(region):
    sx = sum(x for x, y in region)
    sy = sum(y for x, y in region)
    return (sx / len(region), sy / len(region))


def save_centers(centers, path):
    with open(path, "w", encoding="utf-8") as f:
        for x, y in centers:
            f.write(f"{x:.2f} {y:.2f}\n")


def voronoi_labels(centers):
    xs, ys = np.meshgrid(np.arange(WIDTH), HEIGHT - 1 - np.arange(HEIGHT))
    dist = np.zeros((len(centers), HEIGHT, WIDTH))
    for i, (cx, cy) in enumerate(centers):
        dist[i] = (xs - cx) ** 2 + (ys - cy) ** 2
    return np.argmin(dist, axis=0)


def draw_dataset(pixels, points):
    for x, y in points:
        pixels[HEIGHT - 1 - y, x] = pixels[HEIGHT - 1 - y, x] * 0.9


def draw_centers(image, centers):
    draw = ImageDraw.Draw(image)
    for x, y in centers:
        cx, cy = x, HEIGHT - 1 - y
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill="red")


def make_centers_image(points, centers, out_path):
    pixels = np.full((HEIGHT, WIDTH, 3), 255.0)
    draw_dataset(pixels, points)
    image = Image.fromarray(pixels.astype(np.uint8))
    draw_centers(image, centers)
    image.save(out_path)


def make_voronoi_image(points, centers, out_path):
    labels = voronoi_labels(centers)
    pixels = np.array(COLORS, dtype=float)[labels % len(COLORS)]
    border = np.zeros((HEIGHT, WIDTH), dtype=bool)
    border[:, 1:] |= labels[:, 1:] != labels[:, :-1]
    border[1:, :] |= labels[1:, :] != labels[:-1, :]
    pixels[border] = (0, 0, 255)
    draw_dataset(pixels, points)
    image = Image.fromarray(pixels.astype(np.uint8))
    draw_centers(image, centers)
    image.save(out_path)


def main():
    dataset = sys.argv[1] if len(sys.argv) > 1 else "DS4.txt"
    points = read_points(dataset)
    regions = find_regions(points)
    centers = [find_center(r) for r in regions]
    save_centers(centers, "centers.txt")
    make_centers_image(points, centers, "centers.png")
    make_voronoi_image(points, centers, "voronoi.png")
    print(f"Зчитано точок: {len(points)}")
    print(f"Знайдено зв'язаних областей: {len(regions)}")
    print("Центри ваги збережено у файл centers.txt")
    print("Зображення збережено у файли centers.png і voronoi.png")


if __name__ == "__main__":
    main()
