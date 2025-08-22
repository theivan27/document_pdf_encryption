import sys
from pathlib import Path
try:
    from docx2pdf import convert
    from PyPDF2 import PdfWriter, PdfReader
    from PIL import Image
    import pandas as pd
except ImportError:
    print("Required packages are not installed. Please run:")
    print("pip install python-docx-pdf PyPDF2 Pillow pandas openpyxl")
    sys.exit(1)

def convert_to_pdf(input_path, output_path):
    """Convert various file types to PDF."""
    input_path = Path(input_path)
    output_path = Path(output_path)
    
    if input_path.suffix.lower() in ['.docx', '.doc']:
        # Convert Word document to PDF
        convert(input_path, output_path)
    elif input_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp']:
        # Convert image to PDF
        image = Image.open(input_path)
        rgb_image = image.convert('RGB')
        rgb_image.save(output_path)
    else:
        raise ValueError(f"Unsupported file type: {input_path.suffix}")

def encrypt_pdf(input_pdf, output_pdf, password):
    """Add password protection to a PDF file."""
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    # Add all pages to the writer
    for page in reader.pages:
        writer.add_page(page)

    # Encrypt with the provided password
    writer.encrypt(password)

    # Save the encrypted PDF
    with open(output_pdf, "wb") as output_file:
        writer.write(output_file)

def process_single_file(input_file, output_file, password):
    """Process a single file with the given input, output and password."""
    try:
        # If input is not already a PDF, convert it first
        if not input_file.lower().endswith('.pdf'):
            temp_pdf = str(Path(output_file).with_suffix('.temp.pdf'))
            convert_to_pdf(input_file, temp_pdf)
            input_pdf = temp_pdf
        else:
            input_pdf = input_file

        # Encrypt the PDF
        encrypt_pdf(input_pdf, output_file, password)

        # Clean up temporary file if it exists
        if 'temp_pdf' in locals():
            Path(temp_pdf).unlink(missing_ok=True)

        print(f"Successfully created encrypted PDF: {output_file}")
        return True

    except Exception as e:
        print(f"Error processing {input_file}: {str(e)}")
        return False

def ensure_folders_exist():
    """Create input and output folders if they don't exist."""
    input_folder = Path("input_files")
    output_folder = Path("output_files")
    
    input_folder.mkdir(exist_ok=True)
    output_folder.mkdir(exist_ok=True)
    
    return input_folder, output_folder

def main():
    if len(sys.argv) != 2:
        print("Usage: python pdf_converter.py <excel_file>")
        print("Excel file should have columns: filename, password")
        print("\nNote: Place all input files in the 'input_files' folder.")
        sys.exit(1)

    excel_file = sys.argv[1]
    input_folder, output_folder = ensure_folders_exist()
    
    try:
        # Read the Excel file
        df = pd.read_excel(excel_file)
        
        # Verify required columns exist
        required_columns = ['filename', 'password']
        if not all(col in df.columns for col in required_columns):
            print(f"Excel file must contain these columns: {', '.join(required_columns)}")
            sys.exit(1)
        
        # Process each file
        success_count = 0
        total_files = len(df)
        
        for index, row in df.iterrows():
            # Get the filename and password from Excel
            filename = str(row['filename'])
            password = str(row['password'])
            
            # Construct full input path (from input folder)
            input_file = str(input_folder / filename)
            
            # Create output filename in output folder
            output_filename = Path(filename).stem + '.pdf'
            if filename.lower().endswith('.pdf'):
                output_filename = Path(filename).stem + '_encrypted.pdf'
            output_file = str(output_folder / output_filename)
            
            if process_single_file(input_file, output_file, password):
                success_count += 1
        
        # Print summary
        print(f"\nProcessing complete!")
        print(f"Successfully processed {success_count} out of {total_files} files")
        
    except Exception as e:
        print(f"An error occurred while processing the Excel file: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
