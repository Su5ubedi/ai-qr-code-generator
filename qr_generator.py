# QR Code Generator for Biox Systems
# Simple application to generate QR codes from URL input

import qrcode

def generate_qr_code(url, filename="qr_code.png"):
    """
    Generate a QR code from a given URL

    Args:
        url (str): The URL to encode in the QR code
        filename (str): The filename to save the QR code image

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Create QR code instance with basic configuration
        qr = qrcode.QRCode(
            version=1,          # Controls the size of the QR Code (1-40)
            error_correction=qrcode.constants.ERROR_CORRECT_L,  # Error correction level
            box_size=10,        # Size of each box in pixels
            border=4,           # Border size in boxes
        )

        # Add data to the QR code
        qr.add_data(url)
        qr.make(fit=True)

        # Create image from QR code
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image
        img.save(filename)
        print(f"QR code generated successfully and saved as '{filename}'")

        # Display image (optional - requires PIL)
        img.show()

        return True

    except Exception as e:
        print(f"Error generating QR code: {e}")
        return False

def main():
    """
    Main function to run the QR code generator application
    """
    print("=" * 50)
    print("    QR Code Generator - Biox Systems")
    print("    https://www.bioxsystems.com/")
    print("=" * 50)

    while True:
        # Get URL input from user
        url = input("\nEnter a URL to generate QR code (or 'quit' to exit): ").strip()

        # Check if user wants to quit
        if url.lower() in ['quit', 'exit', 'q']:
            print("Thank you for using QR Code Generator!")
            break

        # Validate URL input
        if not url:
            print("Please enter a valid URL.")
            continue

        # Add https:// if not present
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            print(f"Added https:// to URL: {url}")

        # Generate filename based on domain
        try:
            domain = url.split('/')[2].replace('www.', '').replace('.', '_')
            filename = f"qr_code_{domain}.png"
        except:
            filename = "qr_code.png"

        # Generate QR code
        success = generate_qr_code(url, filename)

        if success:
            print(f"QR code contains: {url}")

        # Ask if user wants to generate another QR code
        another = input("\nGenerate another QR code? (y/n): ").strip().lower()
        if another not in ['y', 'yes']:
            print("Thank you for using QR Code Generator!")
            break

if __name__ == "__main__":
    main()