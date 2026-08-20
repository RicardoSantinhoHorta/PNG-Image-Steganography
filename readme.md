# PNG Image Steganography
Ricardo Santinho Horta -  
**Date:** December 14, 2025

---

## 1. General Description

This project allows you to hide a text message inside a PNG image and later retrieve it by comparing the modified image with the original.  

The objective of this project was to learn and improve the following topics:
- Manual manipulation of image pixels using Python and Pillow.
- Encoding text messages into image data (steganography).
- Reading and decoding messages by comparing modified and original images.
- Working with bits, binary representation, and pixel channels (RGBA).
- Modularizing code for encoding, decoding, and utility functions.
- Debugging image data and understanding pixel-level modifications.

---

## 2. Project Structure

- main.py
- img_message.png
- original_image.png

---

## 3. Files

| Files | Responsibilities |
|-----------|-----------------|
| `main.py` | Main script for hiding and reading messages in PNG images. |
| `img_1.png` | Original image used to hide messages. |
| `img_message.png` | Image generated containing hidden message. |

---

## 4. Execution

To execute the program, run:

> py main.py

You will be prompted to choose between two modes:
1. **Hide a message** - Enter the original image path and the message to hide.  
2. **Read a message** - Enter the path of the image with the hidden message and the original image to decode.

---

## 5. Dependencies

- Pillow

Windows: `pip install pillow` or `python -m pip install pillow`  

Linux & MacOS: `pip3 install pillow` or `python3 -m pip install pillow`

---

## 6. Authorship

Work developed in the field of learning.  
Ricardo Santinho Horta
