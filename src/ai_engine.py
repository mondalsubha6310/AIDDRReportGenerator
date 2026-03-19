def generate_ddr_prompt(text):
    return text

def generate_ddr(text):
    report = f"""
1. Property Issue Summary:
{text[:200] if text else "Not Available"}

2. Area-wise Observations:
Basic observations extracted from provided data.

3. Probable Root Cause:
Unable to determine precisely. Needs expert review.

4. Severity Assessment:
Moderate (based on available limited data)

5. Recommended Actions:
- Conduct detailed inspection
- Consult professional technician
- Verify all affected areas

6. Additional Notes:
This is a system-generated basic report.

7. Missing or Unclear Information:
Detailed measurements, exact damage extent, timeline
"""
    return report