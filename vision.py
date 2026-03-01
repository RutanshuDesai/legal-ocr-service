import os
from pathlib import Path
from google.cloud import vision
from google.oauth2 import service_account
import fitz  # PyMuPDF

SERVICE_ACCOUNT_JSON = os.environ.get(
    "VISION_SA_FILE", "/secrets/vision/service_account.json"
)
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}


def _get_client() -> vision.ImageAnnotatorClient:
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_JSON,
        scopes=["https://www.googleapis.com/auth/cloud-platform"],
    )
    return vision.ImageAnnotatorClient(credentials=credentials)


_client: vision.ImageAnnotatorClient | None = None


def get_client() -> vision.ImageAnnotatorClient:
    global _client
    if _client is None:
        _client = _get_client()
    return _client


def ocr_image_bytes(image_bytes: bytes) -> str:
    """Run Cloud Vision document_text_detection on raw image bytes."""
    client = get_client()
    image = vision.Image(content=image_bytes)
    image_context = vision.ImageContext(language_hints=["gu"])

    response = client.document_text_detection(
        image=image, image_context=image_context
    )

    if response.error.message:
        raise RuntimeError(response.error.message)

    annotation = response.full_text_annotation
    return annotation.text if annotation else ""


def ocr_image_file(path: str) -> str:
    """OCR a single image file (PNG, JPG, TIF, etc.)."""
    return ocr_image_bytes(Path(path).read_bytes())


def ocr_pdf_file(path: str, dpi: int = 300) -> str:
    """Convert each PDF page to a high-res image, then OCR with Cloud Vision."""
    doc = fitz.open(path)
    all_text: list[str] = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        pix = page.get_pixmap(dpi=dpi)
        img_bytes = pix.tobytes("png")
        page_text = ocr_image_bytes(img_bytes)
        all_text.append(page_text)

    doc.close()
    return "\n\n".join(all_text)


def vision_ocr(file_path: str) -> str:
    """Run Vision API OCR on an image or PDF file. Entry point for the app."""
    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        return ocr_pdf_file(file_path)
    elif suffix in IMAGE_EXTENSIONS:
        return ocr_image_file(file_path)
    else:
        raise ValueError(f"Unsupported file type: {suffix}")
