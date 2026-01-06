# Dithering

Allows applying Floyd-Steinberg and Atkinson dithering to images.

## Usage

With `uv`:

```sh
uv sync
uv run -m src.main --input data/mandrill.png --method floyd    # For Floyd-Steinberg
uv run -m src.main --input data/mandrill.png --method atkinson # For Atkinson
```

|Floyd|Atkinson|
|-|-|
|![floyd](./output_floyd.jpg)|![atkinson](./output_atkinson.jpg)|