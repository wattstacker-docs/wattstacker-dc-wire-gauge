#!/usr/bin/env python3
"""Calculate minimum copper AWG wire gauge for DC solar/battery runs."""
import argparse, json
from pathlib import Path

DATA = json.loads((Path(__file__).with_name("awg_ampacity.json")).read_text())
ORDER = ["14", "12", "10", "8", "6", "4", "2", "1", "1/0", "2/0", "4/0"]

def recommend_awg(volts: float, amps: float, one_way_ft: float, max_drop_pct: float = 3.0) -> dict:
    max_vdrop = volts * (max_drop_pct / 100.0)
    rt_ft = one_way_ft * 2.0
    for awg in ORDER:
        if DATA["dc_chassis_max_ampacity_75c"][awg] < amps * 1.25:
            continue
        r = (DATA["copper_ohm_per_1000ft_20c"][awg] * rt_ft) / 1000.0
        vdrop = amps * r
        if vdrop <= max_vdrop:
            return {"awg": awg, "voltage_drop_v": round(vdrop, 3), "voltage_drop_pct": round(100 * vdrop / volts, 2), "power_loss_w": round(vdrop * amps, 2)}
    return {"awg": "4/0+", "voltage_drop_v": None, "voltage_drop_pct": None, "note": "Parallel conductors or raise bank voltage"}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--volts", type=float, default=12.8)
    ap.add_argument("--amps", type=float, default=40.0)
    ap.add_argument("--feet", type=float, default=10.0)
    ap.add_argument("--max-drop", type=float, default=3.0)
    a = ap.parse_args()
    print(json.dumps(recommend_awg(a.volts, a.amps, a.feet, a.max_drop), indent=2))
