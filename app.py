import streamlit as st
import io
from huggingface_hub import InferenceClient
from authtoken import auth_token

# --- Hugging Face Configuration ---

client = InferenceClient(
    provider="hf-inference",
    api_key=auth_token,
)

st.set_page_config(
    page_title="Stable Bud - Image Generator (Hugging Face API)", 
    layout="wide"
)

# --- API Generation Logic ---

def generate_image(prompt_text):
    """
    Generates the image by calling the Hugging Face Inference API.
    """
    # output is a PIL.Image object
    image = client.text_to_image(
        prompt_text,
        model="stabilityai/stable-diffusion-xl-base-1.0",
    )

    return image

# --- Main Layout ---

st.title("☁️ Stable Bud: Hugging Face API Edition")
st.markdown("This app uses the Hugging Face Inference API, so no local model download is needed!")

# 1. User Input
prompt_input = st.text_input(
    label="Image Prompt:", 
    value="A watercolor painting of an astronaut in a futuristic city nestled in a canyon, warm light, highly detailed.", 
    help="Describe the image you want to generate."
)
    

# 3. Generate Button
if st.button("✨ Generate Image", type="primary", use_container_width=True):
    if not prompt_input:
        st.error("Please enter a text prompt before generating.")
    else:
        # Pass parameters to the API generation function
        generated_image = generate_image(prompt_input)
        
        if generated_image:
            # 4. Display Output
            st.subheader("Generated Image")
            st.image(generated_image, caption=f"Prompt: {prompt_input}", use_column_width=True)

            # 5. Download Button
            buf = io.BytesIO()
            generated_image.save(buf, format="PNG")
            byte_im = buf.getvalue()
            
            st.download_button(
                label="Download Image",
                data=byte_im,
                file_name="generated_image.png",
                mime="image/png",
                use_container_width=True
            )
