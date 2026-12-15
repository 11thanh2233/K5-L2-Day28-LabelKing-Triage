"""Kiểm sức khỏe track nhãn 3D trước khi đóng job CVAT, và đẩy cờ lên CVAT.

Chỉ dùng nhãn, điểm LiDAR (support.csv, bev_points.json) và ego.json; không dùng dự đoán của mô hình.
Năm phép kiểm, mỗi cờ kèm số đo:
  GHOST   track mọi frame 0 điểm, l/w/h không đổi, nằm ngoài cung mất điểm
  CLASS   kích thước track gần trung vị một class khác hẳn class đang ghi
  SIZE    cả ba chiều cùng lớn hơn trung vị class (hệ số chung > 1,2)
  YAW     xe (class 1–3) đổi hướng > 150° giữa hai frame liền nhau (đã bù xoay của xe thu)
  JUMP    vận tốc (đã bù chuyển động xe thu) đổi đột ngột trong một frame
  SWAP    hai track gần nhau mà vị trí dự đoán theo vận tốc khớp chéo tốt hơn khớp thẳng (đổi ID)

  python src/tinh-nang/track_health.py --pack data                     # in bảng cờ cho 5 sequence
  python src/tinh-nang/track_health.py --pack data --json ket-qua/health.json
  python src/tinh-nang/track_health.py --pack data --seq sequence_05 --cvat http://localhost:8080
"""
from __future__ import annotations

import argparse
import base64
import csv
import io
import json
import math
import os
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

SEQS = [f"sequence_0{i}" for i in range(1, 6)]
CLASS_NAMES = {1: "car", 2: "van", 3: "bus", 4: "two_wheeler", 5: "pedestrian"}


# ---------------------------------------------------------------- đọc gói
def load(pack: Path, seq: str) -> dict:
    root = pack / seq
    with open(root / "labels.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lab = {
        "frame": np.array([int(r["frame"]) for r in rows]),
        "id": np.array([int(r["track_id"]) for r in rows]),
        "box": np.array([[float(r[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")] for r in rows]),
        "cls": np.array([int(float(r["cls"])) for r in rows]),
    }
    pts = {}
    with open(root / "support.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["src"] == "label":
                pts[(int(r["frame"]), int(r["id"]))] = int(r["n_points"])
    ego = json.loads((root / "ego.json").read_text(encoding="utf-8"))
    T = [None if e is None else np.array(e + [[0.0, 0.0, 1.0]]) for e in ego["T"]]
    bev = json.loads((root / "bev_points.json").read_text(encoding="utf-8"))
    clouds = [np.frombuffer(base64.b64decode(s), "<i2").reshape(-1, 2) * bev["scale_m"] for s in bev["frames"]]
    return {"seq": seq, "lab": lab, "pts": pts, "T": T, "clouds": clouds, "n": len(T)}


def dead_sectors(clouds, min_bins=6):
    """{frame: (độ_từ, độ_đến)} khi >= min_bins ô 10° liền nhau gần như không có điểm."""
    out = {}
    for f, P in enumerate(clouds):
        h, _ = np.histogram(np.degrees(np.arctan2(P[:, 1], P[:, 0])), bins=36, range=(-180, 180))
        empty = np.concatenate([h, h]) < 5
        best = run = 0
        start = None
        for i, e in enumerate(empty):
            run = run + 1 if e else 0
            if run > best:
                best, start = run, i - run + 1
        if best >= min_bins:
            lo = -180 + 10 * (start % 36)
            out[f] = (lo, lo + 10 * min(best, 36))
    return out


def in_sector(sector, x, y, pad=5):
    if not sector:
        return False
    a = math.degrees(math.atan2(y, x))
    return any(sector[0] - pad <= a + k <= sector[1] + pad for k in (-360, 0, 360))


def to_world(T):
    """Ma trận đưa tọa độ frame k về hệ của frame đầu đoạn liên tục chứa k (None ở khoảng đứt thì mở đoạn mới)."""
    acc, seg = [np.eye(3)], [0]
    for k in range(1, len(T)):
        if T[k] is None:
            acc.append(np.eye(3)); seg.append(seg[-1] + 1)
        else:
            acc.append(acc[-1] @ np.linalg.inv(T[k])); seg.append(seg[-1])
    return acc, seg


def wrap_deg(a):
    return (a + 180) % 360 - 180


# ---------------------------------------------------------------- kiểm
def check(d: dict) -> list:
    lab, pts = d["lab"], d["pts"]
    dead = dead_sectors(d["clouds"])
    acc, seg = to_world(d["T"])
    prior = {c: np.median(lab["box"][lab["cls"] == c, 3:6], 0) for c in np.unique(lab["cls"])}
    flags = []
    wpos = {}  # {track: {frame: (seg, xy thế giới)}}
    tracks = {}
    for i in np.lexsort((lab["frame"], lab["id"])):
        tracks.setdefault(int(lab["id"][i]), []).append(int(i))
    for tid, rows in tracks.items():
        fr = lab["frame"][rows]
        B = lab["box"][rows]
        cls = int(np.bincount(lab["cls"][rows]).argmax())
        npts = np.array([pts.get((int(f), tid), 0) for f in fr])
        med = np.median(B[:, 3:6], 0)

        def flag(kind, frames, msg):
            flags.append({"seq": d["seq"], "track": tid, "kind": kind, "frames": [int(f) for f in frames], "evidence": msg})

        # GHOST
        in_dead = [in_sector(dead.get(int(f)), *B[k, :2]) for k, f in enumerate(fr)]
        if len(rows) >= 3 and npts.mean() <= 0.5 and B[:, 3:6].std(0).max() < 0.005 and np.mean(in_dead) < 0.5:
            dist = np.hypot(B[:, 0], B[:, 1])
            flag("GHOST", fr, f"{int((npts == 0).sum())}/{len(rows)} frame 0 điểm ở {dist.min():.0f}–{dist.max():.0f} m, "
                              f"l/w/h cố định {med[0]:.2f}/{med[1]:.2f}/{med[2]:.2f}, ngoài cung mất điểm")
            continue
        # CLASS: gần class khác hơn hẳn class đang ghi (so log khoảng cách tới trung vị)
        dist_c = {c: float(np.abs(np.log(med / p)).sum()) for c, p in prior.items()}
        best = min(dist_c, key=dist_c.get)
        if best != cls and dist_c[cls] > 0.6 and dist_c[best] < 0.25 and len(rows) >= 3:
            flag("CLASS", fr, f"ghi class {cls} nhưng l/w/h {med[0]:.2f}/{med[1]:.2f}/{med[2]:.2f} gần trung vị class {best} "
                              f"({prior[best][0]:.2f}/{prior[best][1]:.2f}/{prior[best][2]:.2f}); lệch log {dist_c[cls]:.2f} so với {dist_c[best]:.2f}")
        # SIZE: cả ba chiều cùng phóng
        r = med / prior[cls]
        k = float(np.exp(np.log(r).mean()))
        if cls == 1 and k > 1.2 and r.min() > 1.1 and len(rows) >= 3:
            fix = med / k
            flag("SIZE", fr, f"l/w/h {med[0]:.2f}/{med[1]:.2f}/{med[2]:.2f} lớn hơn trung vị class {cls} {k:.2f} lần ở cả ba chiều; "
                             f"gợi ý {fix[0]:.2f}/{fix[1]:.2f}/{fix[2]:.2f}")
        # YAW và JUMP trong hệ thế giới
        W, H = [], []
        for k_, f in enumerate(fr):
            A = acc[int(f)]
            W.append((A @ np.array([B[k_, 0], B[k_, 1], 1.0]))[:2])
            wpos.setdefault(tid, {})[int(f)] = (seg[int(f)], W[-1])
            H.append(math.degrees(math.atan2(*(A[:2, :2] @ np.array([math.cos(B[k_, 6]), math.sin(B[k_, 6])]))[::-1])))
        steps = []  # (frame, độ dời thế giới từ frame trước, chỉ số j)
        for j in range(1, len(rows)):
            if fr[j] == fr[j - 1] + 1 and seg[int(fr[j])] == seg[int(fr[j - 1])]:
                steps.append((int(fr[j]), W[j] - W[j - 1], j))
        if cls in (1, 2, 3) and len(rows) >= 4:
            flips = [int(fr[j]) for _, _, j in steps if abs(wrap_deg(H[j] - H[j - 1])) > 150]
            # hướng nhãn ngược chiều chạy suốt track (xe chạy > 3 m/frame)
            moving = [(H[j], math.degrees(math.atan2(v[1], v[0]))) for _, v, j in steps if np.hypot(*v) > 3]
            back = len(moving) >= 3 and np.median([abs(wrap_deg(h - m)) for h, m in moving]) > 150
            if flips or back:
                why = f"hướng đổi > 150° giữa hai frame liền nhau tại f{flips}" if flips else \
                      f"hướng nhãn ngược chiều chạy ở {len(moving)} frame xe đang chạy > 3 m/frame"
                flag("YAW", flips or fr, why)
        if len(steps) >= 4:
            sp = np.array([np.hypot(*v) for _, v, _ in steps])
            base = float(np.median(sp))
            for j in range(1, len(steps)):
                dv = float(np.hypot(*(steps[j][1] - steps[j - 1][1])))
                if dv > max(6.0, 0.8 * base):
                    flag("JUMP", [steps[j][0]], f"vận tốc đổi {dv:.1f} m/frame tại f{steps[j][0]} trong khi track chạy trung vị "
                                                f"{base:.1f} m/frame")
                    break
    # SWAP: dự đoán p(f) = 2 p(f-1) - p(f-2), so khớp thẳng với khớp chéo
    seen = set()
    for f in range(2, d["n"]):
        live = [t for t, P in wpos.items() if all(g in P and P[g][0] == seg[f] for g in (f - 2, f - 1, f))]
        for a in live:
            for b in live:
                if a >= b or np.hypot(*(wpos[a][f][1] - wpos[b][f][1])) > 8:
                    continue
                pa, pb = (2 * wpos[t][f - 1][1] - wpos[t][f - 2][1] for t in (a, b))
                straight = np.hypot(*(wpos[a][f][1] - pa)) + np.hypot(*(wpos[b][f][1] - pb))
                cross = np.hypot(*(wpos[b][f][1] - pa)) + np.hypot(*(wpos[a][f][1] - pb))
                if straight - cross > 3 and (a, b) not in seen:
                    seen.add((a, b))
                    for t, o in ((a, b), (b, a)):
                        flags.append({"seq": d["seq"], "track": t, "kind": "SWAP", "frames": [f],
                                      "evidence": f"với L{o} tại f{f}: khớp thẳng lệch {straight:.1f} m, khớp chéo {cross:.1f} m"})
    return flags


# ---------------------------------------------------------------- CVAT
def cvat_call(url, method, path, user, pwd, body=None, ctype="application/json"):
    req = urllib.request.Request(url.rstrip("/") + path, method=method, data=body)
    req.add_header("Authorization", "Basic " + base64.b64encode(f"{user}:{pwd}".encode()).decode())
    if body is not None:
        req.add_header("Content-Type", ctype)
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def pcd_zip(clouds) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f, P in enumerate(clouds):
            head = (f"VERSION 0.7\nFIELDS x y z\nSIZE 4 4 4\nTYPE F F F\nCOUNT 1 1 1\nWIDTH {len(P)}\nHEIGHT 1\n"
                    f"VIEWPOINT 0 0 0 1 0 0 0\nPOINTS {len(P)}\nDATA ascii\n")
            z.writestr(f"{f:06d}.pcd", head + "\n".join(f"{x:.2f} {y:.2f} 0" for x, y in P) + "\n")
    return buf.getvalue()


def push_cvat(d, flags, url, user, pwd, name):
    """Tạo task 3D: đám mây BEV (z = 0), nhãn dạng track cuboid, thuộc tính 'health' đổi theo frame."""
    kinds = ["ok", "GHOST", "CLASS", "SIZE", "YAW", "JUMP", "SWAP"]
    labels = [{"name": n, "type": "cuboid", "attributes": [
        {"name": "health", "mutable": True, "input_type": "select", "default_value": "ok", "values": kinds},
        {"name": "track_id", "mutable": False, "input_type": "text", "default_value": "", "values": []}]}
        for n in CLASS_NAMES.values()]
    task = cvat_call(url, "POST", "/api/tasks", user, pwd, json.dumps({"name": name, "labels": labels}).encode())
    tid = task["id"]
    boundary = "----trackhealth" + str(int(time.time()))
    zbytes = pcd_zip(d["clouds"])
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image_quality\"\r\n\r\n70\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"client_files[0]\"; filename=\"{d['seq']}.zip\"\r\n"
            f"Content-Type: application/zip\r\n\r\n").encode() + zbytes + f"\r\n--{boundary}--\r\n".encode()
    rq = cvat_call(url, "POST", f"/api/tasks/{tid}/data", user, pwd, body, f"multipart/form-data; boundary={boundary}")
    for _ in range(300):
        st = cvat_call(url, "GET", f"/api/requests/{rq['rq_id']}", user, pwd)
        if st["status"] in ("finished", "failed"):
            break
        time.sleep(2)
    if st["status"] != "finished":
        sys.exit(f"CVAT không tạo được dữ liệu: {st.get('message')}")
    lab_ids = {l["name"]: l for l in cvat_call(url, "GET", f"/api/labels?task_id={tid}&page_size=50", user, pwd)["results"]}
    bad = {}
    for fl in flags:
        for f in fl["frames"]:
            bad.setdefault((fl["track"], f), fl["kind"])
    lab = d["lab"]
    tracks = []
    for t in sorted(set(lab["id"].tolist())):
        rows = sorted(np.flatnonzero(lab["id"] == t), key=lambda i: lab["frame"][i])
        L = lab_ids[CLASS_NAMES[int(np.bincount(lab["cls"][rows]).argmax())]]
        a_h = next(a for a in L["attributes"] if a["name"] == "health")
        a_t = next(a for a in L["attributes"] if a["name"] == "track_id")
        shapes, prev = [], None
        for i in rows:
            f = int(lab["frame"][i]); x, y, z, l, w, h, yaw = lab["box"][i]
            if prev is not None and f > prev + 1:
                shapes.append({**shapes[-1], "frame": prev + 1, "outside": True})
            shapes.append({"type": "cuboid", "frame": f, "outside": False, "occluded": False, "z_order": 0, "rotation": 0,
                           "points": [float(x), float(y), float(z), 0, 0, float(yaw), float(l), float(w), float(h)] + [0] * 7,
                           "attributes": [{"spec_id": a_h["id"], "value": bad.get((t, f), "ok")}]})
            prev = f
        if prev + 1 < d["n"]:
            shapes.append({**shapes[-1], "frame": prev + 1, "outside": True})
        tracks.append({"frame": shapes[0]["frame"], "label_id": L["id"], "group": 0, "source": "auto",
                       "attributes": [{"spec_id": a_t["id"], "value": str(t)}], "shapes": shapes})
    cvat_call(url, "PUT", f"/api/tasks/{tid}/annotations", user, pwd,
              json.dumps({"version": 0, "tags": [], "shapes": [], "tracks": tracks}).encode())
    return tid, len(tracks)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, default=Path("student_pack"))
    ap.add_argument("--seq", default="all")
    ap.add_argument("--json", type=Path, help="ghi danh sách cờ ra tệp JSON")
    ap.add_argument("--cvat", help="URL CVAT; tạo task 3D có cờ cho --seq (cần CVAT_USER, CVAT_PASS)")
    a = ap.parse_args(argv)
    seqs = SEQS if a.seq == "all" else [a.seq]
    t0 = time.perf_counter()
    data = {s: load(a.pack, s) for s in seqs}
    flags = [fl for s in seqs for fl in check(data[s])]
    dt = time.perf_counter() - t0
    for fl in flags:
        print(f"{fl['seq']}  L{fl['track']:<6} {fl['kind']:<6} f{fl['frames'][0]}–{fl['frames'][-1]}  {fl['evidence']}")
    n_tr = sum(len(set(d["lab"]["id"].tolist())) for d in data.values())
    print(f"{len(flags)} cờ trên {n_tr} track nhãn, {len(seqs)} sequence, {dt:.2f} s")
    if a.json:
        a.json.write_text(json.dumps(flags, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.cvat:
        user, pwd = os.environ.get("CVAT_USER"), os.environ.get("CVAT_PASS")
        if not (user and pwd):
            sys.exit("Đặt CVAT_USER và CVAT_PASS trước khi dùng --cvat.")
        for s in seqs:
            tid, n = push_cvat(data[s], [f for f in flags if f["seq"] == s], a.cvat, user, pwd, f"D28-LABELKING-health-{s}")
            print(f"CVAT task {tid}: {s}, {n} track, lọc theo thuộc tính health != ok để xem cờ")


if __name__ == "__main__":
    main()
