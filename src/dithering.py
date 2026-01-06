from PIL import Image
import numpy as np

FLOYD_MASK = np.array([[1, 0, 7], [-1, 1, 3], [0, 1, 5], [1, 1, 1]])
ATKINSON_MASK = np.array(
    [[1, 0, 1], [2, 0, 1], [-1, 1, 1], [0, 1, 1], [1, 1, 1], [0, 2, 1]]
)


def apply_mask(
    data: np.ndarray, mask: np.ndarray, divisor: float
) -> np.ndarray:
    width, height = data.shape
    data = data.copy().astype(np.int32).reshape(-1, 1).flatten() / 255.0
    output = np.zeros_like(data)

    for x in range(data.shape[0]):
        val = data[x] > 0.5
        err = (data[x] - int(val)) / divisor
        for dx, dy, factor in mask:
            n_pos = x + dx + dy * width
            if 0 <= n_pos < data.shape[0]:
                data[n_pos] += err * factor
        output[x] = int(val)

    output = output.reshape((width, height))
    return output * 255


def floyd(data: np.ndarray) -> Image.Image:
    convolved = apply_mask(data, FLOYD_MASK, 16.0)
    filtered = convolved > 128
    return Image.fromarray(filtered)


def atkinson(data: np.ndarray) -> Image.Image:
    convolved = apply_mask(data, ATKINSON_MASK, 8.0)
    filtered = convolved > 128
    return Image.fromarray(filtered)


def read_image(
    file_path: str, rotate: int, max_width: int = 1024
) -> Image.Image:
    with Image.open(file_path) as img:
        img.load()

        width, height = img.size
        print(f"Original image size: {width}x{height}")

        if rotate != 0:
            match rotate:
                case 90:
                    img = img.transpose(Image.Transpose.ROTATE_90)
                case 180:
                    img = img.transpose(Image.Transpose.ROTATE_180)
                case 270:
                    img = img.transpose(Image.Transpose.ROTATE_270)

        # Resize if too large
        if max_width > 0 and img.width > max_width:
            aspect_ratio = img.width / img.height
            n_height = int(max_width / aspect_ratio)
            img = img.resize((max_width, n_height), Image.Resampling.LANCZOS)

        # Convert to grayscale if not already
        img.load()
        return img.convert("L")


def apply_dithering(
    input_file: str,
    output_file: str,
    method: str,
    rotate: int,
    max_width: int = -1,
):
    image = read_image(input_file, rotate, max_width)

    data = np.array(image)

    if method == "floyd":
        dithered_image = floyd(data)
    elif method == "atkinson":
        dithered_image = atkinson(data)
    else:
        raise ValueError(f"Unknown dithering method: {method}")

    print(
        f"Output image size: {dithered_image.size[0]}x{dithered_image.size[1]}"
    )

    dithered_image.save(output_file, format="jpeg")
