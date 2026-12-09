from pathlib import Path

path = Path("parceltrack_benchmark/report.py")
source = path.read_text(encoding="utf-8")

# Compact typography and tables so the generated PDF remains within 4–7 pages.
source = source.replace("fontName=regular, fontSize=6.5, leading=8)", "fontName=regular, fontSize=6.0, leading=6.8)")
source = source.replace("fontName=bold, fontSize=6.5, leading=8)", "fontName=bold, fontSize=6.0, leading=6.8)")
source = source.replace('("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)',
                        '("TOPPADDING", (0,0), (-1,-1), 1.5), ("BOTTOMPADDING", (0,0), (-1,-1), 1.5)')
source = source.replace(
    '    story += [P("Повторный запуск: docker compose up --build --abort-on-container-exit --exit-code-from benchmark. Полные CSV, JSON, планы и HTML/PDF создаются в каталоге results/.", "LabNote")]\n',
    ""
)

old_indexes = '''    idx_rows = [["Набор", "СУБД", "Индекс", "мс"]]
    for r in index_timings:
        idx_rows.append([r["dataset"], r["engine"], r["index_name"], _fmt(r["elapsed_ms"], 2)])
    story += [make_table(idx_rows, [18*mm, 28*mm, 94*mm, 18*mm]),
'''
new_indexes = '''    index_lookup = {(r["index_name"], r["dataset"], r["engine"]): float(r["elapsed_ms"]) for r in index_timings}
    index_names = list(dict.fromkeys(QUERY_INDEXES[q] for q in QUERY_IDS))
    idx_rows = [["Индекс", "Малый SQLite", "Малый PG", "Большой SQLite", "Большой PG"]]
    for name in index_names:
        row = [name]
        for dataset in ("small", "large"):
            for engine in ("SQLite", "PostgreSQL"):
                value = index_lookup.get((name, dataset, engine))
                row.append(_fmt(value, 2))
        idx_rows.append(row)
    story += [make_table(idx_rows, [55*mm, 25*mm, 23*mm, 25*mm, 23*mm]),
'''
if old_indexes in source:
    source = source.replace(old_indexes, new_indexes)

old_growth = '''    grow_rows = [["СУБД", "Q", "A/B", "Малый, мс", "Большой, мс", "Рост"]]
    for engine in engines:
        for q in QUERY_IDS:
            for state in ("A", "B"):
                small, large = lookup.get(("small", engine, q, state)), lookup.get(("large", engine, q, state))
                if small and large:
                    grow_rows.append([engine, q, state, _fmt(small["median_ms"]), _fmt(large["median_ms"]), _fmt(large["median_ms"] / small["median_ms"], 2) + "×"])
    story += [make_table(grow_rows, [28*mm, 10*mm, 12*mm, 26*mm, 26*mm, 20*mm]),
'''
new_growth = '''    grow_rows = [["СУБД", "Q", "A: малый", "A: большой", "A: рост", "B: малый", "B: большой", "B: рост"]]
    for engine in engines:
        for q in QUERY_IDS:
            row = [engine, q]
            for state in ("A", "B"):
                small, large = lookup.get(("small", engine, q, state)), lookup.get(("large", engine, q, state))
                if small and large:
                    row.extend([_fmt(small["median_ms"]), _fmt(large["median_ms"]), _fmt(large["median_ms"] / small["median_ms"], 2) + "×"])
                else:
                    row.extend(["—", "—", "—"])
            grow_rows.append(row)
    story += [make_table(grow_rows, [24*mm, 9*mm, 22*mm, 22*mm, 15*mm, 22*mm, 22*mm, 15*mm]),
'''
if old_growth in source:
    source = source.replace(old_growth, new_growth)

path.write_text(source, encoding="utf-8")
print("Applied compact seven-page report layout")
