# Regional Language Text Extractor (OCR)

A web application for extracting text from scanned PDFs, TIF, and image files using Tesseract OCR. Built with Streamlit, it is easy to deploy on any cloud platform or self-hosted environment. The current deployment uses Google Cloud.

## The Problem

Many legal and administrative documents are written in regional languages and need to be translated into English for use in judicial courts or official purposes. These documents often exist as hard copies, PDFs, or images. Hard copies, in particular, can be easily digitized by scanning them into TIF image files, which can then be uploaded and processed by the application. Extracting text from such documents manually is tedious and error-prone. Existing OCR solutions frequently lack robust support for regional languages or require expensive subscriptions.

## The Solution

This application provides a simple, self-hosted OCR solution that:

- Supports multiple file formats (PDF, TIF, TIFF, PNG, JPG, JPEG), including scanned hard copies uploaded as TIF images
- Works with any language supported by Tesseract (100+ languages)
- Runs entirely in your own infrastructure (no data sent to third parties)
- Offers a clean web interface for non-technical users
- Deploys easily to Google Cloud Run for scalable, low-cost hosting

## Features

- **Multi-format support**: Process scanned PDFs, TIF/TIFF, PNG, and JPEG files
- **Multi-language OCR**: Default configured for Gujarati, but supports all Tesseract languages
- **Simple authentication**: Basic username/password protection
- **One-click download**: Download extracted text as a `.txt` file
- **Cloud-ready**: Containerized with Docker for easy deployment

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Streamlit     │────▶│   PyMuPDF       │────▶│   Tesseract     │
│   Web UI        │     │  (PDF → Image,  │     │   OCR Engine    │
└─────────────────┘     │  skip if image) │     └─────────────────┘
        ▲               └─────────────────┘             │
        │                                               │
        │                                               ▼
┌─────────────────┐                            ┌─────────────────┐
│  File Upload    │                            │  Extracted Text │
│  (PDF/TIF/IMG)  │                            │  (.txt download)│
└─────────────────┘                            └─────────────────┘
```

**Components:**
- **Streamlit**: Web framework providing the user interface
- **PyMuPDF (fitz)**: Converts PDF pages to images for OCR processing if needed
- **Pillow**: Image processing library
- **Tesseract OCR**: Open-source OCR engine for text extraction
- **Google Cloud Platform**: Cloud hosting option for the web application

## Quick Start

### Prerequisites

- Python 3.11+
- Tesseract OCR installed on your system

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/RutanshuDesai/legal-ocr-service.git
   cd legal-ocr-service
   ```

2. **Install Tesseract OCR**

   macOS:
   ```bash
   brew install tesseract tesseract-lang
   ```

   Ubuntu/Debian:
   ```bash
   sudo apt-get install tesseract-ocr tesseract-ocr-guj
   ```

   Windows:
   Download installer from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)

3. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp env-example .env
   ```
   
   Edit `.env` and set your credentials:
   ```
   APP_USERNAME=your_username
   APP_PASSWORD=your_secure_password
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

   The app will be available at `http://localhost:8501`

### Docker

1. **Build the image**
   ```bash
   docker build -t ocr-app .
   ```

2. **Run the container**
   ```bash
   docker run -p 8080:8080 \
     -e APP_USERNAME=your_username \
     -e APP_PASSWORD=your_password \
     ocr-app
   ```

   The app will be available at `http://localhost:8080`

## GCP Cloud Run Deployment
*Refer sample_cloud_run.sh file to see the details*

## Project Structure

```
pdf-translation-business/
├── app.py              # Streamlit web application
├── translation.py      # OCR processing logic
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container configuration
├── env-example         # Example environment file
├── sample_cloud_run.sh # GCP deployment reference commands
└── LICENSE             # MIT License
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - Open source OCR engine
- [Streamlit](https://streamlit.io/) - Web framework for data apps
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF processing library
