# QR Code Generator

A simple Python application that generates QR codes from URL inputs for Biox Systems.

## Features
- Convert any URL to a QR code
- Automatic file naming based on domain
- Simple command-line interface
- Generated images are saved as PNG files

## Requirements
- Python 3.7 or higher
- qrcode library
- Pillow (PIL)

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python qr_generator.py
```

Enter a URL when prompted (e.g., "www.bioxsystems.com") and the QR code will be generated and saved as a PNG file.

## Example
```
Enter a URL to generate QR code: www.bioxsystems.com
Added https:// to URL: https://www.bioxsystems.com
QR code generated successfully and saved as 'qr_code_bioxsystems_com.png'
```

## Files
- `qr_generator.py` - Main application code
- `requirements.txt` - Python dependencies
- `manifest.json` - Project metadata
- `README.md` - This file

## Assignment
Created for Biox Systems QR Code Generator assignment. Generates QR codes for URL inputs as specified in the requirements.