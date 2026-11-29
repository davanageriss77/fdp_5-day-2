
from PIL import Image, ImageFilter, ImageEnhance, ImageOps


# ==================================================
# PRAGYANAI IMAGE PROCESSING MODULE
# Digital Image Processing using Python and Pillow
# ==================================================


# --------------------------------------------------
# 1. GRAYSCALE CONVERSION
# --------------------------------------------------

def grayscale(image):
    """
    Convert a colour image into grayscale.

    Input:
        image: PIL Image

    Output:
        Grayscale image in RGB format.
    """

    return ImageOps.grayscale(image).convert("RGB")


# --------------------------------------------------
# 2. GAUSSIAN BLUR
# --------------------------------------------------

def blur(image, intensity=5):
    """
    Apply Gaussian Blur to an image.

    Input:
        image: PIL Image
        intensity: Blur radius (1-20)

    Output:
        Blurred image.
    """

    return image.filter(
        ImageFilter.GaussianBlur(radius=intensity)
    )


# --------------------------------------------------
# 3. EDGE DETECTION
# --------------------------------------------------

def edge_detection(image):
    """
    Detect edges using Pillow FIND_EDGES filter.

    Input:
        image: PIL Image

    Output:
        Image containing detected edges.
    """

    return image.filter(
        ImageFilter.FIND_EDGES
    )


# --------------------------------------------------
# 4. IMAGE SHARPENING
# --------------------------------------------------

def sharpening(image, intensity=2.0):
    """
    Enhance image sharpness.

    Input:
        image: PIL Image
        intensity:
            0 = Blurred
            1 = Original
            >1 = Sharper

    Output:
        Sharpened image.
    """

    enhancer = ImageEnhance.Sharpness(image)

    return enhancer.enhance(intensity)


# --------------------------------------------------
# 5. BRIGHTNESS ADJUSTMENT
# --------------------------------------------------

def brightness(image, intensity=1.5):
    """
    Adjust image brightness.

    Input:
        image: PIL Image
        intensity:
            0 = Black
            1 = Original
            >1 = Brighter

    Output:
        Brightness-adjusted image.
    """

    enhancer = ImageEnhance.Brightness(image)

    return enhancer.enhance(intensity)


# --------------------------------------------------
# 6. CONTRAST ADJUSTMENT
# --------------------------------------------------

def contrast(image, intensity=1.5):
    """
    Adjust image contrast.

    Input:
        image: PIL Image
        intensity:
            0 = Solid grey image
            1 = Original
            >1 = Higher contrast

    Output:
        Contrast-adjusted image.
    """

    enhancer = ImageEnhance.Contrast(image)

    return enhancer.enhance(intensity)


# --------------------------------------------------
# 7. IMAGE ROTATION
# --------------------------------------------------

def rotation(image, angle=90):
    """
    Rotate an image by a specified angle.

    Input:
        image: PIL Image
        angle: Rotation angle in degrees

    Output:
        Rotated image.

    expand=True prevents clipping.
    """

    return image.rotate(
        angle,
        expand=True,
        resample=Image.Resampling.BICUBIC
    )


# --------------------------------------------------
# 8. IMAGE RESIZING
# --------------------------------------------------

def resizing(image, width=500, height=500):
    """
    Resize an image using high-quality resampling.

    Input:
        image: PIL Image
        width: New image width
        height: New image height

    Output:
        Resized image.
    """

    return image.resize(
        (int(width), int(height)),
        Image.Resampling.LANCZOS
    )


# --------------------------------------------------
# 9. IMAGE COLOUR INVERSION
# --------------------------------------------------

def inversion(image):
    """
    Invert RGB image colours.

    Input:
        image: PIL Image

    Output:
        Image with inverted RGB colours.
    """

    rgb_image = image.convert("RGB")

    return ImageOps.invert(rgb_image)


# --------------------------------------------------
# 10. RGB CHANNEL EXTRACTION
# --------------------------------------------------

def rgb_channel(image, channel="Red"):
    """
    Extract an individual RGB colour channel.

    Input:
        image: PIL Image
        channel: Red, Green or Blue

    Output:
        Image showing the selected RGB channel.

    Other two channels are set to zero.
    """

    image = image.convert("RGB")

    red, green, blue = image.split()

    zero = Image.new("L", image.size, 0)

    if channel == "Red":

        return Image.merge(
            "RGB",
            (red, zero, zero)
        )

    elif channel == "Green":

        return Image.merge(
            "RGB",
            (zero, green, zero)
        )

    elif channel == "Blue":

        return Image.merge(
            "RGB",
            (zero, zero, blue)
        )

    else:

        raise ValueError(
            "Invalid channel. Select Red, Green or Blue."
        )


# --------------------------------------------------
# 11. IMAGE RESHAPE
# --------------------------------------------------

def reshape_image(image, width=500, height=500):
    """
    Change image dimensions and aspect ratio.

    Unlike proportional resizing, this operation
    stretches or compresses the image to the
    specified dimensions.

    Input:
        image: PIL Image
        width: New image width
        height: New image height

    Output:
        Reshaped image.
    """

    return image.resize(
        (int(width), int(height)),
        Image.Resampling.BICUBIC
    )


# --------------------------------------------------
# 12. IMAGE ENHANCEMENT
# --------------------------------------------------

def image_enhancement(
    image,
    colour=1.5,
    sharpness=2.0,
    detail=1.5
):
    """
    Enhance colour, sharpness and contrast.

    Input:
        image: PIL Image

        colour:
            Colour enhancement factor.

        sharpness:
            Sharpness enhancement factor.

        detail:
            Contrast enhancement factor.

    Output:
        Enhanced image.
    """

    # Colour enhancement
    image = ImageEnhance.Color(image).enhance(
        colour
    )

    # Sharpness enhancement
    image = ImageEnhance.Sharpness(image).enhance(
        sharpness
    )

    # Contrast enhancement
    image = ImageEnhance.Contrast(image).enhance(
        detail
    )

    return image


# ==================================================
# END OF PRAGYANAI IMAGE PROCESSING MODULE
# ==================================================
