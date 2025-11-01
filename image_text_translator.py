import pytesseract
from PIL import Image
from deep_translator import GoogleTranslator
from langdetect import detect


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


img = Image.open("random.jpg")
text = pytesseract.image_to_string(img)
print(text)




# Extract text from image
def extract_text_from_image(image_path):
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f"Error extracting text: {e}"

# Detect language
def detect_language(text):
    try:
        return detect(text)
    except:
        return "unknown"

# Translate text
def translate_text(text, target_lang):
    try:
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
        return translated
    except Exception as e:
        return f"Translation error: {e}"

# Main
def main():
    print("  IMAGE TEXT DETECTOR AND TRANSLATOR ")
    image_path = input("Enter image file path: ")
    target_language = input("Enter target language code (e.g., 'en' for English, 'hi' for Hindi, 'mr' for Marathi): ")

    print("\n Extracting text from image...")
    extracted_text = extract_text_from_image(image_path)
    print("\n Extracted Text:\n", extracted_text)

    if not extracted_text:
        print(" No text detected in the image.")
        return

    detected_lang = detect_language(extracted_text)
    print(f"\n Detected Language: {detected_lang}")

    print("\n Translating text...")
    translated_text = translate_text(extracted_text, target_language)
    print(f"\n Translated Text ({target_language}):\n", translated_text)

if __name__ == "__main__":
    main()
