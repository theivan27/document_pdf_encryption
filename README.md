# Document to PDF Converter and Encryptor

This Python script converts various document types to PDF format and adds password protection. It can process multiple files in batch using an Excel configuration file.

## Features

- Converts various file types to PDF:
  - Word documents (.docx, .doc)
  - Images (.jpg, .jpeg, .png, .bmp)
  - Already existing PDFs (encryption only)
- Adds password protection to PDFs
- Batch processing using Excel configuration file
- Organized input/output folder structure

## Prerequisites

Make sure you have Python installed on your system. Then install the required packages:

```bash
pip install python-docx-pdf PyPDF2 Pillow pandas openpyxl
```

## Folder Structure

The script automatically creates two folders:
- `input_files/` - Place all your source documents here
- `output_files/` - Encrypted PDFs will be saved here

## Configuration File Format

Create an Excel file (e.g., `config_file.xlsx`) with the following columns:

| filename | password |
|----------|----------|
| doc1.docx| pass123 |
| doc2.pdf | pass456 |
| pic1.jpg | pass789 |

- `filename`: Name of the file in the input_files folder
- `password`: Password to protect the PDF with

## Usage

1. Place your source files in the `input_files` folder
2. Create your Excel configuration file with filenames and passwords
3. Run the script:
```bash
python pdf_converter.py config_file.xlsx
```

## Output

- Converted and encrypted PDFs will be saved in the `output_files` folder
- Non-PDF files will be converted to PDF format first
- Existing PDFs will be encrypted with the specified password
- Files will be named as follows:
  - For non-PDF files: `original_name.pdf`
  - For PDF files: `original_name_encrypted.pdf`

## Error Handling

- The script will report any errors encountered during processing
- A summary will show how many files were successfully processed
- Failed conversions will be logged but won't stop the batch process

## Example

If your configuration file contains:
```
filename         | password
----------------|----------
report.docx     | pass123
confidential.pdf| pass456
image.jpg       | pass789
```

1. Place `report.docx`, `confidential.pdf`, and `image.jpg` in the `input_files` folder
2. Run the script
3. Check the `output_files` folder for:
   - `report.pdf` (converted and encrypted)
   - `confidential_encrypted.pdf` (encrypted only)
   - `image.pdf` (converted and encrypted)
