from pathlib import Path

path = Path("parceltrack_benchmark/report.py")
source = path.read_text(encoding="utf-8")

# Keep the PDF within the assignment's 4–7 page requirement.
source = source.replace("fontName=regular, fontSize=6.5, leading=8)", "fontName=regular, fontSize=6.0, leading=6.8)")
source = source.replace("fontName=bold, fontSize=6.5, leading=8)", "fontName=bold, fontSize=6.0, leading=6.8)")
source = source.replace('("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)',
                        '("TOPPADDING", (0,0), (-1,-1), 1.5), ("BOTTOMPADDING", (0,0), (-1,-1), 1.5)')

# The run command is already in README; omit this extra footer paragraph to prevent a spill page.
source = source.replace(
    '    story += [P("Повторный запуск: docker compose up --build --abort-on-container-exit --exit-code-from benchmark. Полные CSV, JSON, планы и HTML/PDF создаются в каталоге results/.", "LabNote")]\n',
    ""
)

path.write_text(source, encoding="utf-8")
print("report.py patched for a 7-page PDF")
