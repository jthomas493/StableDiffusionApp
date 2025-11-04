# 🎨 Stable Bud: SDXL Turbo Generator (Streamlit + Hugging Face)

| Technology | Model | Hosting | 
 | ----- | ----- | ----- | 
|  | `stabilityai/sdxl-turbo` | Hugging Face Inference API | 

## ✨ What is Stable Bud?

Stable Bud is a simple, **blazing-fast** text-to-image generator built using Streamlit. Unlike traditional Stable Diffusion applications that require heavy local GPUs and large model downloads, this app leverages the **Hugging Face Inference API** to run the high-speed SDXL Turbo model remotely.

This means you get high-quality images with just 1-4 inference steps, without tying up your local machine!

## 🚀 Key Features

* **Instant Generation:** Powered by SDXL Turbo for near-real-time results.

* **Zero Local GPU Required:** All model computation is handled by the Hugging Face API.

* **Clean UI:** Simple, interactive interface built with Streamlit.

* **Adjustable Parameters:** Fine-tune Guidance Scale and Inference Steps for optimal results.

## 🔑 Setup & Authentication (CRITICAL)

To run this application, you must provide a valid **Hugging Face Access Token**.

1. **Get Your Token:** Create a token (with **Read** permissions is sufficient) from your Hugging Face settings page.

2. **Define `auth_token`:** Ensure this token is available in your environment or defined in a file named `authtoken.py` as a variable called `auth_token`, matching the structure in the provided Python code.

## 💻 How to Run

1. **Install Dependencies:**

``pip install streamlit huggingface-hub pillow``


2. **Run the App:**

``streamlit run stable_diffusion_app.py``


3. **Generate:** Open the local URL in your browser, enter a prompt, and click ✨ Generate Image!