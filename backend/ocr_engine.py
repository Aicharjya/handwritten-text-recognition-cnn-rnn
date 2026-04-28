from paddleocr import PaddleOCR

ocr = PaddleOCR(lang='en', show_log=False)

def extract_text(image_path):

    result = ocr.ocr(image_path)

    extracted_text = []

    for line in result:
        if not line:
            continue

        for word in line:
            if word:
                extracted_text.append(word[1][0])

    return " ".join(extracted_text)