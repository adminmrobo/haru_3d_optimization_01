"""조수 하루의 3차원 실험실 — 최적화 연습 (1~6부) 실험 재현 코드.

실행:  python3 tools/experiment.py
출력:  data/opt_run.json  (시드 고정, 두 번 실행하면 같은 파일)

부별 실험
  1부 기울기 나침반   f(x, y) = x^2 + 3y^2, 점 (2, 1)에서 기울기 · 360방향 훑기 · 앞쪽 차분 오차
  2부 그릇 굴리기     같은 그릇에서 학습률 a를 바꿔 가며 경사하강 걸음 수
  3부 휘어짐 재기     길쭉한 그릇 0.5(x^2 + 25y^2)와 로젠브록 계곡에서 경사하강 vs 뉴턴법
  4부 울타리 안에서   원 x^2 + y^2 = 1 위에서 x + y 최대: 라그랑주 풀이 vs 투영 경사상승
  5부 울퉁불퉁 산     물결 뉴런 sin(w x + b)를 맞히는 손실, 출발점 400곳에서 경사하강
  6부 옵티마이저 대회 로젠브록 계곡에서 경사하강 · 모멘텀 · Adam 경주 + 5부 산에서 성공률
"""
import json
import math
import os

import numpy as np

SEED = 2026
TOL = 1e-3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def r(v, d=4):
    if isinstance(v, (list, tuple, np.ndarray)):
        return [r(x, d) for x in v]
    return round(float(v), d)


# ---------- 1부 기울기 나침반 ----------
def bowl(p):
    x, y = p
    return x * x + 3 * y * y


def bowl_grad(p):
    x, y = p
    return np.array([2 * x, 6 * y])


def part1():
    p = np.array([2.0, 1.0])
    g = bowl_grad(p)
    norm = np.linalg.norm(g)
    ang = math.degrees(math.atan2(g[1], g[0]))
    # 360 방향 훑기: 방향 미분 = g · u
    degs = np.arange(360)
    rates = [float(g @ np.array([math.cos(math.radians(d)), math.sin(math.radians(d))])) for d in degs]
    best = int(np.argmax(rates))
    # 손으로 조금 움직여 재기(앞쪽 차분)
    fd = {}
    for h in (0.1, 0.01, 0.001):
        est = np.array([(bowl(p + h * e) - bowl(p)) / h for e in np.eye(2)])
        fd[str(h)] = {"est": r(est), "err": r(np.linalg.norm(est - g), 5)}
    return {
        "f": "x^2 + 3y^2", "point": [2, 1], "grad": r(g), "norm": r(norm, 3),
        "angle_deg": r(ang, 1), "scan_best_deg": best, "scan_best_rate": r(rates[best], 3),
        "scan_rates": r(rates[::10], 3), "fd": fd,
    }


# ---------- 2부 그릇 굴리기 ----------
def gd(grad, p0, a, max_steps=5000, stop=None, f=None):
    p = np.array(p0, float)
    path = [p.copy()]
    for k in range(1, max_steps + 1):
        p = p - a * grad(p)
        path.append(p.copy())
        if not np.all(np.isfinite(p)) or np.linalg.norm(p) > 1e6:
            return k, path, "diverge"
        if stop(p):
            return k, path, "ok"
    return max_steps, path, "max"


def part2():
    p0 = [4.0, 3.0]
    stop = lambda p: np.linalg.norm(p) < TOL
    runs = []
    for a in (0.02, 0.05, 0.1, 0.25, 0.3, 0.34):
        k, path, st = gd(bowl_grad, p0, a, stop=stop)
        runs.append({"a": a, "steps": k, "status": st,
                     "path": r(path[:min(len(path), 40)], 3)})
    return {"f": "x^2 + 3y^2", "start": p0, "L": 6, "mu": 2,
            "a_best_theory": 0.25, "a_limit": r(2 / 6, 3), "tol": TOL, "runs": runs}


# ---------- 3부 휘어짐 재기 ----------
def rosen(p):
    x, y = p
    return (1 - x) ** 2 + 100 * (y - x * x) ** 2


def rosen_grad(p):
    x, y = p
    return np.array([-2 * (1 - x) - 400 * x * (y - x * x), 200 * (y - x * x)])


def rosen_hess(p):
    x, y = p
    return np.array([[2 - 400 * (y - x * x) + 800 * x * x, -400 * x], [-400 * x, 200.0]])


def part3():
    # (가) 길쭉한 그릇
    H = np.diag([1.0, 25.0])
    g = lambda p: H @ p
    p0 = [4.0, 1.0]
    stop = lambda p: np.linalg.norm(p) < TOL
    a = 2 / (1 + 25)
    k_gd, path_gd, _ = gd(g, p0, a, stop=stop)
    p = np.array(p0)
    newton = [p.copy()]
    p = p - np.linalg.solve(H, g(p))
    newton.append(p.copy())
    ellipse = {"f": "0.5(x^2 + 25y^2)", "eig": [1, 25], "cond": 25, "a": r(a, 4),
               "gd_steps": k_gd, "newton_steps": 1, "gd_path": r(path_gd[:60], 3),
               "newton_path": r(newton, 3), "laplacian": 26}
    # (나) 로젠브록 계곡
    start = [-1.2, 1.0]
    goal = np.array([1.0, 1.0])
    stop2 = lambda p: np.linalg.norm(p - goal) < TOL
    k_r, path_r, st_r = gd(rosen_grad, start, 0.001, max_steps=50000, stop=stop2)
    p = np.array(start)
    npath = [p.copy()]
    for k in range(1, 200):
        p = p - np.linalg.solve(rosen_hess(p), rosen_grad(p))
        npath.append(p.copy())
        if stop2(p):
            break
    keep = np.unique(np.linspace(0, len(path_r) - 1, 80).astype(int))
    rosen_res = {"f": "(1-x)^2 + 100(y-x^2)^2", "start": start, "a": 0.001,
                 "gd_steps": k_r, "gd_status": st_r, "newton_steps": len(npath) - 1,
                 "gd_path": r([path_r[i] for i in keep], 3), "newton_path": r(npath, 3)}
    return {"ellipse": ellipse, "rosen": rosen_res}


# ---------- 4부 울타리 안에서 ----------
def part4():
    s = 1 / math.sqrt(2)
    cand = [(s, s), (-s, -s)]
    vals = [x + y for x, y in cand]
    lam = 1 / (2 * s)          # 1 = 2·lam·x  (L = f - lam·g, g = x^2 + y^2 - 1)
    # 투영 경사상승: 한 걸음 오르고 원 위로 되돌림
    p = np.array([-1.0, 0.0])
    path = [p.copy()]
    k = 0
    for k in range(1, 1000):
        p = p + 0.1 * np.array([1.0, 1.0])
        p = p / np.linalg.norm(p)
        path.append(p.copy())
        if np.linalg.norm(p - np.array([s, s])) < TOL:
            break
    return {"f": "x + y", "g": "x^2 + y^2 = 1", "candidates": r(cand), "values": r(vals, 3),
            "max": r(math.sqrt(2), 3), "min": r(-math.sqrt(2), 3), "point": r([s, s], 3),
            "lambda": r(lam, 3), "proj_steps": k, "proj_path": r(path, 3)}


# ---------- 5부 울퉁불퉁 산 ----------
def wave_data():
    x = np.linspace(-2, 2, 41)
    y = np.sin(3 * x + 0.5)
    return x, y


def wave_loss(p, x, y):
    w, b = p
    return float(np.mean((np.sin(w * x + b) - y) ** 2))


def wave_grad(p, x, y):
    w, b = p
    z = w * x + b
    e = np.sin(z) - y
    c = np.cos(z)
    return np.array([np.mean(2 * e * c * x), np.mean(2 * e * c)])


def run_opt(name, grad, p0, steps, lr):
    p = np.array(p0, float)
    m = np.zeros(2)
    v = np.zeros(2)
    path = [p.copy()]
    for t in range(1, steps + 1):
        g = grad(p)
        if name == "gd":
            p = p - lr * g
        elif name == "momentum":
            m = 0.9 * m + g
            p = p - lr * m
        elif name == "adam":
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            mh = m / (1 - 0.9 ** t)
            vh = v / (1 - 0.999 ** t)
            p = p - lr * mh / (np.sqrt(vh) + 1e-8)
        path.append(p.copy())
        if not np.all(np.isfinite(p)):
            break
    return p, path


def part5():
    x, y = wave_data()
    # 뉴런 한 개 계산(인포그래픽 예시 다시 계산)
    xs = np.array([0.2, 0.5, 0.43])
    ws = np.array([0.4, 0.26, 0.3])
    z = float(xs @ ws + 0.1)
    neuron = {"z": r(z, 3), "sigmoid": r(1 / (1 + math.exp(-z)), 3), "relu": r(max(0, z), 3)}
    # 지형
    W = np.linspace(-6, 6, 61)
    B = np.linspace(-math.pi, math.pi, 41)
    grid = [[r(wave_loss((w, b), x, y), 3) for w in W] for b in B]
    # 출발점 400곳에서 경사하강
    g = lambda p: wave_grad(p, x, y)
    ends = []
    for w0 in np.linspace(-6, 6, 20):
        for b0 in np.linspace(-math.pi, math.pi, 20):
            p, _ = run_opt("gd", g, [w0, b0], 3000, 0.05)
            ends.append(p)
    losses = np.array([wave_loss(p, x, y) for p in ends])
    good = int(np.sum(losses < 1e-3))
    # 끝난 골짜기 종류(손실 값으로 묶기)
    kinds = sorted({round(float(l), 2) for l in losses})
    rng = np.random.default_rng(SEED)
    demo_idx = rng.choice(len(ends), 8, replace=False)
    return {"model": "sin(w x + b)", "target": "sin(3x + 0.5)", "n_points": 41,
            "neuron_example": neuron, "W": r(W, 2), "B": r(B, 3), "grid": grid,
            "starts": 400, "global_hits": good, "global_rate": r(good / 400, 3),
            "end_loss_kinds": kinds[:12], "n_end_kinds": len(kinds),
            "demo_ends": r([ends[i] for i in demo_idx], 3)}


# ---------- 6부 옵티마이저 대회 ----------
def part6():
    goal = np.array([1.0, 1.0])
    race = []
    settings = {"gd": 0.001, "momentum": 0.0002, "adam": 0.02}
    for name, lr in settings.items():
        p, path = run_opt(name, rosen_grad, [-1.2, 1.0], 20000, lr)
        dist = [float(np.linalg.norm(q - goal)) for q in path]
        hit = next((i for i, d in enumerate(dist) if d < 0.01), None)
        keep = np.unique(np.linspace(0, min(len(path) - 1, 6000), 80).astype(int))
        race.append({"name": name, "lr": lr, "steps_to_0.01": hit,
                     "final_dist": r(dist[-1], 5), "path": r([path[i] for i in keep], 3)})
    x, y = wave_data()
    g = lambda p: wave_grad(p, x, y)
    hill = {}
    for name, lr in {"gd": 0.05, "momentum": 0.01, "adam": 0.05}.items():
        hits = 0
        for w0 in np.linspace(-6, 6, 20):
            for b0 in np.linspace(-math.pi, math.pi, 20):
                p, _ = run_opt(name, g, [w0, b0], 3000, lr)
                hits += wave_loss(p, x, y) < 1e-3
        hill[name] = {"lr": lr, "hits": int(hits), "rate": r(hits / 400, 3)}
    return {"race": race, "hill": hill}


def main():
    np.random.seed(SEED)
    out = {"seed": SEED, "tol": TOL,
           "part1": part1(), "part2": part2(), "part3": part3(),
           "part4": part4(), "part5": part5(), "part6": part6()}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    path = os.path.join(ROOT, "data", "opt_run.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
    print(path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
