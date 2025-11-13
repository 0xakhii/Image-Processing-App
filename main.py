import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datasets import load_dataset
from skimage import transform, filters
import numpy as np
import typer

app = typer.Typer(help="image processing CLI")

def process_images(
    dataset: str = "ylecun/mnist",
    split: str = "train",
    start: int = 0,
    limit: int = 9,
    rows: int = 3,
    cols: int = 3,
    size: int = 64,
    angle: float = 30.0,
    output: str = "output.png",
):
    ds = load_dataset(dataset)
    images = (ds[split].shuffle(seed=42).select(range(limit))["image"])
    fig, axes = plt.subplots(rows, cols, figsize=(2*cols, 2*rows))
    for ax, img in zip(axes.flat, images):
        arr = np.array(img).astype(np.float32) / 255.0
        resized = transform.resize(arr, (size, size), anti_aliasing=True)
        rotated = transform.rotate(resized, angle)
        edges = filters.sobel(rotated)
        ax.imshow(edges, cmap="gray")
        ax.axis("off")

    plt.tight_layout()
    plt.savefig(output, bbox_inches="tight", pad_inches=0)
    print(f"Saved processed montage to {output}")


@app.command()
def process(
    dataset: str = typer.Option("ylecun/mnist", help="Dataset Path"),
    split: str = typer.Option("train", help="Dataset split"),
    start: int = typer.Option(0, help="Start index within the split"),
    limit: int = typer.Option(9, help="Number of images to process"),
    rows: int = typer.Option(3, help="Number of rows"),
    cols: int = typer.Option(3, help="Number of columns"),
    size: int = typer.Option(64, help="Image resize dimension"),
    angle: float = typer.Option(30.0, help="Rotation angle in degrees"),
    output: str = typer.Option("output.png", help="Path to save the output image."),
):
    process_images(dataset, split, start, limit, rows, cols, size, angle, output)


if __name__ == "__main__":
    app()
