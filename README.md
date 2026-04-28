# Handwritten Text Recognition using CNN and RNN

This project is a deep learning-based system that converts handwritten text into digital text. It utilizes OCR techniques along with deep learning models for accurate text recognition from images.

## Features
- Handwritten text recognition from images
- OCR using PaddleOCR
- Feature extraction using deep learning models (CNN)
- Sequence modeling for text recognition
- Image preprocessing for improved accuracy
- Simple frontend interface for input

## Technologies Used
- Python
- NumPy
- PaddlePaddle
- PaddleOCR
- PyTorch (if used for model components)
- OpenCV (if used)

## Project Structure
- `/backend` → Handles OCR processing and model logic
  - `main.py` → Main execution file
  - `ocr_engine.py` → Core OCR and recognition logic
- `/frontend` → User interface
  - `index.html` → Input interface

## How It Works
1. User uploads or provides an image
2. Image is preprocessed (resizing, normalization)
3. PaddleOCR processes the image
4. Deep learning model extracts features
5. Recognized text is returned as output

## Purpose
The purpose of this project is to demonstrate how deep learning and OCR technologies can be used to convert handwritten text into digital form.

## Author
Aicharjya Baruah
