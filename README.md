# Image Processing App

A small Python app that loads MNIST images, applies resize/rotate/edge-detect, and saves an image.

## Clone the Repo

```bash
git clone git@github.com:0xakhii/Image-Processing-App.git image_processing && cd image_processing
```

## Quick start with Docker

1) Build the image

```bash
docker build -t pyapp .
```

2) Show CLI help ([See Options](#cli-options))

```bash
docker run --rm pyapp --help
```

3) Run and write output to your working directory

Mount the current folder using docker volume so the output file is saved on the host.

```bash
docker run --rm -v "$PWD:/image_processing" pyapp \
  --rows 3 --cols 3 \
  --size 64 --angle 30 \
  --output output.png
```

example (No image processing):

```bash
docker run --rm -v "$PWD:/image_processing" pyapp \
  --limit 1 --rows 1 --cols 1 \
  --size 28 --angle 0 \
  --output output.png
```

## CLI options

- `--dataset` (default: `ylecun/mnist`): Hugging Face dataset repo id
- `--split` (default: `train`): dataset split
- `--start` (default: `0`): start index within split
- `--limit` (default: `9`): number of images to process
- `--rows` (default: `3`): rows in the montage grid
- `--cols` (default: `3`): columns in the montage grid
- `--size` (default: `64`): resize dimension (size × size)
- `--angle` (default: `30.0`): rotation angle in degrees
- `--output` (default: `output.png`): output path for the montage image
