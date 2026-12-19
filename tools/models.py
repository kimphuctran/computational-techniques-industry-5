"""Evaluate the model over the control settings available in the browser."""
import csv
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def axis(key, label, values, default):
    return [key, label, values, default]


def metric(key, label, unit="", scale=1, decimals=2):
    return [key, label, unit, scale, decimals]


def whole(key, label):
    return metric(key, label, "", 1, 0)


def spec():
    """Axes, displayed metrics, row label and context for this experiment."""
    axes = [
        axis('penalty', 'Penalty per heavy pair', [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10], 6),
        axis('setup', 'Changeover time (units)', [0, 1, 2, 3, 4], 1),
    ]
    metrics = [
        metric('objective', 'Weighted cost'),
        whole('tardiness', 'Total tardiness'),
        whole('finish', 'Finish time'),
        whole('heavy_pairs', 'Heavy pairs'),
    ]
    return axes, metrics, 'order', (
        'One time unit is ten minutes. Weighted cost adds the heavy-pair penalty to total '
        'tardiness. Job codes show the processing order. The first schedule minimises this '
        'cost, using fewer heavy pairs to break a tie.'
    )


def generate():
    axes, metrics, label, context = spec()
    table = {}
    indices = [range(len(a[2])) for a in axes]
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "results.csv"
        for point in product(*indices):
            options = []
            for (key, _, values, _), i in zip(axes, point):
                options.extend(["--" + key, str(values[i])])
            subprocess.run(
                [sys.executable, "lab.py", *options, "--csv", str(target)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            with target.open(encoding="utf-8", newline="") as stream:
                header, *rows = csv.reader(stream)
            if not rows or label not in header or any(m[0] not in header for m in metrics):
                raise ValueError(f"Unexpected data for {options}")
            table[",".join(map(str, point))] = rows
    return dict(
        axes=axes, metrics=metrics, label=label, context=context,
        header=header, table=table,
    )
