from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import base64
import traceback

app = Flask(__name__)
CORS(app)

# 🔑 Replace with your real OpenAI API key
client = OpenAI(api_key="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")

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        # Get uploaded image
        file = request.files["image"]
        image_bytes = file.read()

        # Convert to base64 string
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        # Prompt for GPT-4o
        prompt = (
            "You are ReUSEAI, a recycling assistant. "
            "Look at this image and suggest 3 safe, simple, and creative ways "
            "to reuse or recycle the object in the picture. "
            "Each idea should be one sentence only."
        )

        # ✅ Correct API for new SDK
        response = client.responses.create(
            model="gpt-4o-mini",
            input=[
                {
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": prompt},
                        {"type": "input_image", "image_url": f"data:image/jpeg;base64,{image_base64}"}
                    ]
                }
            ]
        )

        # Extract model output text
        text_output = response.output_text
        return jsonify({"result": text_output})

    except Exception as e:
        print("\n--- ERROR START ---")
        traceback.print_exc()
        print("--- ERROR END ---\n")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run()
from flask import Flask, request, jsonify
from flask_cors import CORS