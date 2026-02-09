import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
import io

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_landing_page(
    business_model,
    website_url,
    targeted_region,
    b2b_b2c,
    target_audience,
    primary_keywords,
    screenshot_path,   # <-- ab URL nahi, PATH
    competitor_website=None
):
    # Load image using PIL
    image = Image.open(screenshot_path)

    # Convert image to bytes
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format="JPEG")
    image_bytes = img_byte_arr.getvalue()

    prompt = f"""
        You are a Conversion Rate Optimization, SEO, and Mobile UX expert.

        Analyze the mobile landing page using:
        1. Business & marketing context
        2. Mobile full-page screenshot

        Business Details:
        - Business Model: {business_model}
        - Website URL: {website_url}
        - Targeted Region: {targeted_region}
        - Market Type: {b2b_b2c}
        - Target Audience: {target_audience}
        - Primary Keywords: {primary_keywords}
        - Competitor Website: {competitor_website or "Not provided"}

        Generate a well-structured landing page optimization report with:

        1. Overall Landing Page Score (0–100)
        2. Conversion Optimization (CRO)
        3. SEO Recommendations
        4. Mobile UX / UI Issues
        5. CTA & Funnel Improvements
        6. Content Improvements
        7. Technical Fix Suggestions
        8. Priority Fix List (High / Medium / Low)
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[
            types.Part.from_text(text=prompt),
            types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/jpeg"
            )
        ]
    )

    print(response.text)


if __name__ == "__main__":
    report = analyze_landing_page(
        business_model="SEO audit & website optimization SaaS",
        website_url="https://neilpatel.com/seo-analyzer/",
        targeted_region="India",
        b2b_b2c="B2B",
        target_audience="Website owners, SEO experts",
        primary_keywords="seo audit tool, website analysis",
        screenshot_path="/Users/amit/Documents/Amit/Landing Page Tool/Screenshot_2026.jpg",
        competitor_website=""
    )

    print("\n===== AI OPTIMIZATION REPORT =====\n")
    print(report)
