"""Build the ONI, RONI and weekly Nino CSVs from the frozen NOAA CPC files in archive/.

Run from the repo root: python3 scripts/build.py
"""
import csv
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"
SEASONS = ["DJF", "JFM", "FMA", "MAM", "AMJ", "MJJ", "JJA", "JAS", "ASO", "SON", "OND", "NDJ"]
COLOURS = {"red": "El Niño", "blue": "La Niña"}


def ascii_index(fname):
    out = {}
    for line in (A / fname).read_text().splitlines()[1:]:
        parts = line.split()
        out[(int(parts[1]), parts[0])] = (float(parts[-2]) if len(parts) == 4 else None, float(parts[-1]))
    return out


def noaa_phases(fname):
    """Phase as NOAA colours it in its published table: red/warm = El Nino, blue/cold = La Nina, else neutral."""
    t = (A / fname).read_text()
    out = {}
    for row in re.split(r"<tr[^>]*>", t):
        cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, flags=re.S)
        year = re.sub(r"<[^>]+>", "", cells[0]).strip() if cells else ""
        if not re.fullmatch(r"\d{4}", year):
            continue
        for s, c in zip(SEASONS, cells[1:13]):
            if not re.sub(r"<[^>]+>", "", c).strip():
                continue
            if re.search(r"color:\s*red|roni-warm", c):
                out[(int(year), s)] = "El Niño"
            elif re.search(r"color:\s*blue|roni-cold|roni-cool", c):
                out[(int(year), s)] = "La Niña"
            else:
                out[(int(year), s)] = "Neutral"
    return out


def seasons():
    oni, roni = ascii_index("oni.ascii.txt"), ascii_index("RONI.ascii.txt")
    p_oni, p_roni = noaa_phases("oni-v6-table.html"), noaa_phases("roni-table.html")
    rows = []
    for (y, s), (sst, anom) in oni.items():
        m = SEASONS.index(s) + 1  # centre month of the three-month season
        rows.append(dict(season=s, year=y, centre_month=f"{y}-{m:02d}-01", nino34_sst_c=sst, oni=anom,
                         oni_phase=p_oni.get((y, s), ""), roni=roni.get((y, s), (None, ""))[1],
                         roni_phase=p_roni.get((y, s), "")))
    return rows


def episodes(rows, index):
    out, run = [], []
    key = f"{index}_phase"
    for i, r in enumerate(rows + [{key: None}]):
        if run and r[key] == rows[run[0]][key]:
            run.append(i)
            continue
        if run and rows[run[0]][key] in COLOURS.values():
            ep = [rows[j] for j in run]
            peak = max(ep, key=lambda x: abs(x[index]))
            out.append(dict(index=index.upper(), phase=ep[0][key], start=f'{ep[0]["season"]} {ep[0]["year"]}',
                            end=f'{ep[-1]["season"]} {ep[-1]["year"]}', seasons=len(ep), peak=peak[index],
                            peak_season=f'{peak["season"]} {peak["year"]}',
                            ongoing="yes" if run[-1] == len(rows) - 1 else "no"))
        run = [i] if r[key] else []
    return out


def weekly():
    rows = []
    for line in (A / "wksst9120.for").read_text().splitlines():
        m = re.match(r"\s*(\d{2}[A-Z]{3}\d{4})(.*)", line)
        if not m:
            continue
        v = [float(x) for x in re.findall(r"-?\d+\.\d", m.group(2))]
        week = datetime.strptime(m.group(1).title(), "%d%b%Y").date().isoformat()
        rows.append(dict(week_centre=week, nino12_sst_c=v[0], nino12_anomaly_c=v[1], nino3_sst_c=v[2],
                         nino3_anomaly_c=v[3], nino34_sst_c=v[4], nino34_anomaly_c=v[5],
                         nino4_sst_c=v[6], nino4_anomaly_c=v[7]))
    return rows


def write(name, rows):
    with open(D / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))


if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    s = seasons()
    write("seasons.csv", s)
    write("episodes.csv", episodes(s, "oni") + episodes(s, "roni"))
    write("nino-weekly.csv", weekly())
