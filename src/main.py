from extractor import extract_pdf_data
from processor import merge_reports
from ai_engine import generate_ddr
from report_generator import attach_images, save_report

def main():
    print("🚀 Project Started...")

    try:
        print("Reading PDFs...")

        inspection_text, inspection_images = extract_pdf_data(
            "data/sample_inspection.pdf", "output/images"
        )

        thermal_text, thermal_images = extract_pdf_data(
            "data/sample_thermal.pdf", "output/images"
        )

        print("Extraction Done!")

        combined_text = merge_reports(inspection_text, thermal_text)

        print("Calling AI...")

        ddr = generate_ddr(combined_text)

        print("Generating report...")

        final_report = attach_images(ddr, inspection_images + thermal_images)

        save_report(final_report)

        print("✅ DDR Report Generated Successfully!")

    except Exception as e:
        print("❌ ERROR:", e)


if __name__ == "__main__":
    main() 