
import json
from pathlib import Path

from pypdf import PdfReader
from src.document_ai.analyzer import ResumeAnalyzer

def extract_pdf_text(pdf_path):
    path = Path(pdf_path)

    # Check whether PDF exists
    if not path.exists():
        raise FileNotFoundError(
            f"Resume not found: {pdf_path}"
        )

    # Check file extension
    if path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file")

    # Read PDF
    reader = PdfReader(str(path))

    text = ""

    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"

    # Check extracted text
    if not text.strip():
        raise ValueError(
            "No readable text found in PDF"
        )

    return text

def main():
    print("\nENTERPRISE AI RESUME ANALYZER")
    print("==============================")

    try:
        pdf_path = input("Enter resume PDF path: ")

        job_description = input(
            "Enter job description: "
        )

        # Extract resume text
        resume_text = extract_pdf_text(pdf_path)

        # Initialize analyzer
        analyzer = ResumeAnalyzer()

        # Analyze resume
        result = analyzer.analyze_resume(
            resume_text,
            job_description
        )

        print("\nCANDIDATE ANALYSIS")
        print("==================")

        print(
            json.dumps(
                result,
                indent=4,
                ensure_ascii=False
            )
        )

        # Create reports folder
        output_folder = Path("reports")
        output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        # Save analysis result
        output_path = output_folder / "resume_analysis.json"

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                result,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nAnalysis saved:", output_path)

    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
