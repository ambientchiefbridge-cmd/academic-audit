"""Recompute the screen dimensions and count separated experimental marks in the OA manuscript."""
import json
from pathlib import Path
import re
import numpy as np
from pypdf import PdfReader
from scipy.ndimage import find_objects, label


def require(condition, message):
    if not condition:
        raise ValueError(message)


def orange_marks(image):
    # Origin is the upper left pixel of the image object on manuscript page 19.
    require((image["/Width"], image["/Height"]) == (5400, 3600), "Figure resolution changed")
    require(image["/ColorSpace"] == "/DeviceRGB" and image["/BitsPerComponent"] == 8,
            "Figure encoding changed")
    # Read RGB and opacity separately. No resampling or conversion of the pixel grid.
    colors = np.frombuffer(image.get_data(), dtype=np.uint8).reshape(3600, 5400, 3)
    opacity = np.frombuffer(image["/SMask"].get_data(), dtype=np.uint8).reshape(3600, 5400)
    ticks = (colors[:2800, 318, 0] < 40) & (opacity[:2800, 318] > 0)
    centers = [(s.start + s.stop - 1) / 2 for s, in find_objects(label(ticks)[0])]
    require(len(centers) == 6 and np.allclose(np.diff(centers), 508), "Check the six axis marks")
    y5, y0 = centers[0], centers[-1]
    cutoff = y0 - (y0 - y5) * 2 / 5
    # Include a band below the cutoff to catch a marker crossing the line.
    points = []
    rgb = colors[:int(cutoff + 40)]
    orange = (rgb[:, :, 0] == 255) & (rgb[:, :, 1] == 127) & (rgb[:, :, 2] == 14)
    orange &= opacity[:len(rgb)] > 0
    for rows, cols in find_objects(label(orange)[0]):
        if rows.stop <= 400 and cols.start > 4300:
            continue  # legend only
        # Full markers are about 41 pixels across. Reject specks and merged components.
        w, h = cols.stop - cols.start, rows.stop - rows.start
        require(38 <= w <= 44 and 38 <= h <= 44, "Inspect non-isolated mark near cutoff")
        require(rows.stop - 1 < cutoff - 50, "Review marker close to cutoff")
        x, y = (cols.start + cols.stop - 1) / 2, (rows.start + rows.stop - 1) / 2
        points.append([x, y, round((y0 - y) * 5 / (y0 - y5), 3)])
    return centers, points


def audit(pdf):
    def page(n):
        return " ".join(pdf.pages[n - 1].extract_text().split())

    counts = re.search(r"(\d+) unique cations, and (\d+) unique anions", page(7))
    cations, anions = map(int, counts.groups())
    pairs = cations * anions
    reported = re.search(r"to ([\d,]+) unique ionic liquids", page(21))
    require(pairs == int(reported[1].replace(",", "")), "Pair count changed")
    tests = re.findall(r"Test\s+[-–—\s]+(\d\.\d{3})\s+(\d\.\d{3})\s+(\d\.\d{3})", page(13))
    rows = [list(map(float, row)) for row in tests]
    require(len(rows) == 3, "Expected MLR, RF and XGBoost test rows")
    require(all(rmse >= mae >= 0 for _, rmse, mae in rows), "Error ordering failed")
    require(all(rows[2][0] > r[0] and rows[2][1] < r[1] and rows[2][2] < r[2]
                for r in rows[:2]), "Test-set ranking changed")
    ticks, points = orange_marks(pdf.pages[18]["/Resources"]["/XObject"]["/Im5"])
    require("only five ionic liquids" in page(19), "Check the reference count in the text")
    require([r[1] for r in points] == [202.5, 604.0, 919.0, 1310.0, 1381.0, 1569.0],
            "Marker coordinates differ from the plot_geometry inputs")
    return dict(pair_count=pairs, test_rows=rows, ticks=ticks,
                separated_experimental_marks=points, excess_over_text=len(points) - 5)


if __name__ == "__main__":
    source = Path("pdf_byop-a-generalized-mach-073914.pdf")
    print(json.dumps({"declared_methods_run": audit(PdfReader(source))}, sort_keys=True))
