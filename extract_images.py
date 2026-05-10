import fitz  # PyMuPDF
import os
import argparse

def extract_images_from_pdf(pdf_path, output_dir):
    """
    Extracts all images from a given PDF file and saves them to an output directory.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Open the PDF file
    try:
        pdf_document = fitz.open(pdf_path)
    except Exception as e:
        print(f"Failed to open PDF: {e}")
        return

    image_count = 0

    print(f"Processing '{pdf_path}'...")
    
    # Iterate through all pages
    for page_index in range(len(pdf_document)):
        page = pdf_document[page_index]
        
        # Get a list of all images on the current page
        image_list = page.get_images(full=True)

        if image_list:
            print(f"[+] Found {len(image_list)} images on page {page_index + 1}")
        else:
            # print(f"[-] No images found on page {page_index + 1}")
            pass

        # Iterate through all images on the page
        for image_index, img in enumerate(image_list, start=1):
            xref = img[0] # The xref (reference) of the image
            
            # Extract the image bytes and extension
            base_image = pdf_document.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            # Generate a filename and path
            image_name = f"page_{page_index + 1}_image_{image_index}.{image_ext}"
            image_path = os.path.join(output_dir, image_name)

            # Save the image
            with open(image_path, "wb") as image_file:
                image_file.write(image_bytes)
            
            image_count += 1
            print(f"    -> Saved: {image_path}")

    pdf_document.close()
    print(f"\nFinished! Extracted a total of {image_count} images to '{output_dir}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract all embedded images from a PDF file.")
    parser.add_argument("pdf_path", help="Path to the input PDF file")
    parser.add_argument("-o", "--output", default="extracted_images", help="Output directory to save images (default: ./extracted_images)")
    
    args = parser.parse_args()
    
    if not os.path.isfile(args.pdf_path):
        print(f"Error: The file '{args.pdf_path}' does not exist.")
    else:
        extract_images_from_pdf(args.pdf_path, args.output)
