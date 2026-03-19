def attach_images(report, images):
    section = "\n\n## Images:\n"
    for img in images:
        section += f"![image]({img})\n"
    return report + section

def save_report(report, path="output/DDR_Report.md"):
    with open(path, "w", encoding="utf-8") as f:
        f.write(report)