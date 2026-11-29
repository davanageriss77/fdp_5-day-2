
import streamlit as st
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import io
import numpy as np

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="BEC,BGK,DEPT OF MECH",
    page_icon="PragyanAI_Transperent.png",
    layout="wide"
)

# ==================================================
# APPLICATION HEADER
# ==================================================

st.title("🖼️ PragyanAI Image Processing Studio")

st.markdown("""
Explore 12 fundamental Digital Image Processing
techniques using Python, Pillow, NumPy and Streamlit.

**Upload → Select Operation → Process → Preview → Download**
""")

st.divider()

# ==================================================
# IMAGE PROCESSING FUNCTIONS
# ==================================================

def grayscale(image):
    return ImageOps.grayscale(image).convert("RGB")


def blur(image, intensity):
    return image.filter(
        ImageFilter.GaussianBlur(radius=intensity)
    )


def edge_detection(image):
    return image.filter(ImageFilter.FIND_EDGES)


def sharpening(image, intensity):
    enhancer = ImageEnhance.Sharpness(image)
    return enhancer.enhance(intensity)


def brightness(image, intensity):
    enhancer = ImageEnhance.Brightness(image)
    return enhancer.enhance(intensity)


def contrast(image, intensity):
    enhancer = ImageEnhance.Contrast(image)
    return enhancer.enhance(intensity)


def rotation(image, angle):
    return image.rotate(
        angle,
        expand=True,
        resample=Image.Resampling.BICUBIC
    )


def resizing(image, width, height):
    return image.resize(
        (width, height),
        Image.Resampling.LANCZOS
    )


def inversion(image):
    return ImageOps.invert(image.convert("RGB"))


def rgb_channel(image, channel):
    image = image.convert("RGB")

    r, g, b = image.split()

    if channel == "Red":
        return Image.merge("RGB", (r, Image.new("L", image.size), Image.new("L", image.size)))

    elif channel == "Green":
        return Image.merge("RGB", (Image.new("L", image.size), g, Image.new("L", image.size)))

    elif channel == "Blue":
        return Image.merge("RGB", (Image.new("L", image.size), Image.new("L", image.size), b))

    return image


def reshape_image(image, width, height):
    return image.resize(
        (width, height),
        Image.Resampling.BICUBIC
    )


def image_enhancement(image, colour, sharpness, detail):
    image = ImageEnhance.Color(image).enhance(colour)
    image = ImageEnhance.Sharpness(image).enhance(sharpness)
    image = ImageEnhance.Contrast(image).enhance(detail)

    return image


# ==================================================
# SIDEBAR - IMAGE UPLOAD
# ==================================================

st.sidebar.header("📂 Image Processing Controls")

uploaded_file = st.sidebar.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png", "bmp", "webp"]
)

# ==================================================
# IMAGE PROCESSING OPERATIONS
# ==================================================

operations = [
    "Original",
    "Grayscale",
    "Blur",
    "Edge Detection",
    "Sharpening",
    "Brightness",
    "Contrast",
    "Rotation",
    "Resizing",
    "Inversion",
    "RGB Channel Extraction",
    "Image Reshape",
    "Image Enhancement"
]

operation = st.sidebar.selectbox(
    "Select Image Processing Operation",
    operations
)

# ==================================================
# OPERATION PARAMETERS
# ==================================================

intensity = 5
angle = 90
width = 500
height = 500

channel = "Red"

colour = 1.5
sharpness = 2.0
detail = 1.5

if operation == "Blur":

    intensity = st.sidebar.slider(
        "Blur Intensity",
        1, 20, 5
    )

elif operation == "Sharpening":

    intensity = st.sidebar.slider(
        "Sharpening Intensity",
        1.0, 5.0, 2.0, 0.5
    )

elif operation == "Brightness":

    intensity = st.sidebar.slider(
        "Brightness",
        0.0, 3.0, 1.5, 0.1
    )

elif operation == "Contrast":

    intensity = st.sidebar.slider(
        "Contrast",
        0.0, 3.0, 1.5, 0.1
    )

elif operation == "Rotation":

    angle = st.sidebar.slider(
        "Rotation Angle",
        0, 360, 90, 15
    )

elif operation in ["Resizing", "Image Reshape"]:

    width = st.sidebar.number_input(
        "New Width",
        min_value=1,
        max_value=4000,
        value=500
    )

    height = st.sidebar.number_input(
        "New Height",
        min_value=1,
        max_value=4000,
        value=500
    )

elif operation == "RGB Channel Extraction":

    channel = st.sidebar.selectbox(
        "Select RGB Channel",
        ["Red", "Green", "Blue"]
    )

elif operation == "Image Enhancement":

    colour = st.sidebar.slider(
        "Colour Enhancement",
        0.0, 3.0, 1.5, 0.1
    )

    sharpness = st.sidebar.slider(
        "Sharpness Enhancement",
        0.0, 5.0, 2.0, 0.1
    )

    detail = st.sidebar.slider(
        "Contrast Enhancement",
        0.0, 3.0, 1.5, 0.1
    )


# ==================================================
# IMAGE PROCESSING CONTROLLER
# ==================================================

def apply_processing(image, operation):

    if operation == "Original":
        return image.copy()

    elif operation == "Grayscale":
        return grayscale(image)

    elif operation == "Blur":
        return blur(image, intensity)

    elif operation == "Edge Detection":
        return edge_detection(image)

    elif operation == "Sharpening":
        return sharpening(image, intensity)

    elif operation == "Brightness":
        return brightness(image, intensity)

    elif operation == "Contrast":
        return contrast(image, intensity)

    elif operation == "Rotation":
        return rotation(image, angle)

    elif operation == "Resizing":
        return resizing(image, int(width), int(height))

    elif operation == "Inversion":
        return inversion(image)

    elif operation == "RGB Channel Extraction":
        return rgb_channel(image, channel)

    elif operation == "Image Reshape":
        return reshape_image(image, int(width), int(height))

    elif operation == "Image Enhancement":
        return image_enhancement(
            image,
            colour,
            sharpness,
            detail
        )

    return image.copy()


# ==================================================
# MAIN APPLICATION
# ==================================================

if uploaded_file is not None:

    try:

        # Read uploaded image safely
        original_image = Image.open(uploaded_file).convert("RGB")

        # Process image
        processed_image = apply_processing(
            original_image,
            operation
        )

        # ------------------------------------------
        # ORIGINAL AND PROCESSED IMAGE
        # ------------------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📷 Original Image")

            st.image(
                original_image,
                use_container_width=True
            )

        with col2:

            st.subheader("✨ Processed Image")

            st.image(
                processed_image,
                use_container_width=True
            )

        st.divider()

        # ------------------------------------------
        # IMAGE INFORMATION
        # ------------------------------------------

        st.subheader("📊 Image Information")

        info1, info2, info3, info4 = st.columns(4)

        info1.metric(
            "Original Width",
            f"{original_image.width} px"
        )

        info2.metric(
            "Original Height",
            f"{original_image.height} px"
        )

        info3.metric(
            "Processed Width",
            f"{processed_image.width} px"
        )

        info4.metric(
            "Processed Height",
            f"{processed_image.height} px"
        )

        st.write("**Selected Operation:**", operation)

        if operation == "RGB Channel Extraction":
            st.write("**Selected Channel:**", channel)

        st.divider()

        # ------------------------------------------
        # DOWNLOAD PROCESSED IMAGE
        # ------------------------------------------

        output_buffer = io.BytesIO()

        processed_image.save(
            output_buffer,
            format="PNG"
        )

        st.download_button(
            label="⬇️ Download Processed Image",
            data=output_buffer.getvalue(),
            file_name="pragyanai_processed_image.png",
            mime="image/png",
            use_container_width=True
        )

    except Exception as e:

        st.error(f"Error processing image: {e}")

else:

    # ------------------------------------------
    # WELCOME SCREEN
    # ------------------------------------------

    st.info(
        "Please upload an image using the sidebar "
        "to start image processing."
    )

    st.subheader("📚 Available Image Processing Operations")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        **1. Grayscale**

        Convert colour images into grayscale.

        **2. Blur**

        Reduce image details using Gaussian Blur.

        **3. Edge Detection**

        Identify boundaries and edges.

        **4. Sharpening**

        Enhance image details.
        """)

    with col2:

        st.markdown("""
        **5. Brightness**

        Increase or decrease image brightness.

        **6. Contrast**

        Adjust differences between light and dark regions.

        **7. Rotation**

        Rotate images through selected angles.

        **8. Resizing**

        Change image dimensions.
        """)

    with col3:

        st.markdown("""
        **9. Inversion**

        Invert image colours.

        **10. RGB Channel Extraction**

        Extract Red, Green or Blue channels.

        **11. Image Reshape**

        Change image dimensions and aspect ratio.

        **12. Image Enhancement**

        Enhance colour, sharpness and contrast.
        """)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        <h4>BEC,BAGALKOTE</h4>
        <p>Python & Computer Lab</p>
        <p>Learn • Experiment • Build • Deploy</p>
    </div>
    """,
    unsafe_allow_html=True
)
