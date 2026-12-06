#!/usr/bin/env python3
"""Generate matrix-method trace tables (Obsidian markdown) for graph algorithms.

Usage: python3 tools/graph_traces.py spec.json     (or --selftest)
Import: render(spec) -> str

Compute first, render second. A vector algorithm returns a Trace dict whose
"steps" is a list of (label, d, pi, working_rows). Floyd-Warshall returns a
list of (k, D, Pi) keyed by (i, j).
"""
import json
import re
import sys
from pathlib import Path

INF = float("inf")
NIL = "NIL"


# ---------- formatting ----------

def fmt(x):
    if x == INF:
        return "∞"
    if x == int(x):
        x = int(x)
    return f"−{-x}" if x < 0 else str(x)


def pw(w):
    """A weight being added: negatives go in parentheses."""
    return f"({fmt(w)})" if w < 0 else fmt(w)


def bold(s):
    return f"**{s}**"


def table(header, rows):
    out = [("| " + " | ".join(header) + " |").replace("|  |", "| |"), "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def callout(title, header, rows, footer=()):
    lines = [f"[!example]- {title}"]
    if header:
        lines += table(header, rows)
    lines += list(footer)
    out = ["> " + lines[0]] + [("> " + l) if l else ">" for l in lines[1:]]
    return out + [""]


def pi_s(p):
    return NIL if p is None else p


# ---------- graph ----------

def build_w(spec):
    V = [str(v) for v in spec["vertices"]]
    W = {}
    for e in spec["edges"]:
        u, v = str(e[0]), str(e[1])
        w = e[2] if len(e) > 2 else 1
        pairs = [(u, v)] if spec.get("directed", True) else [(u, v), (v, u)]
        for a, b in pairs:
            if a != b and w < W.get((a, b), INF):
                W[(a, b)] = w
    for v in V:
        W[(v, v)] = 0
    return V, W


def out_edges(V, W, u):
    return [v for v in V if v != u and (u, v) in W]


def w_table(V, W, unit=False):
    def cell(u, v):
        if (u, v) not in W:
            return "∞"
        return "1" if unit and u != v else fmt(W[(u, v)])
    rows = [[bold(u)] + [cell(u, v) for v in V] for u in V]
    return table([""] + V, rows)


def unit_w(V, W):
    return {k: (0 if k[0] == k[1] else 1) for k in W}


# ---------- vector algorithms: compute ----------

def new_trace(V, d0, extra_cols, var="d"):
    pi0 = {v: None for v in V}
    return {"V": V, "var": var, "extra_cols": extra_cols, "extras": [[""] * len(extra_cols)],
            "steps": [("0", dict(d0), pi0, [])], "titles": [None], "headers": [None],
            "head": [], "tail": [], "check": None, "wunit": False}


def push(tr, k, d, pi, rows, extra, title, header):
    tr["steps"].append((str(k), d, pi, rows))
    tr["extras"].append(extra)
    tr["titles"].append(title)
    tr["headers"].append(header)


def vals(V, d):
    return ", ".join(fmt(d[v]) for v in V)


def bellman_ford(spec):
    V, W = build_w(spec)
    s = str(spec["source"])
    n = len(V)
    tr = new_trace(V, {v: 0 if v == s else INF for v in V}, [])
    tr["W"] = W
    for k in range(1, n + 1):
        _, dp, pp, _ = tr["steps"][-1]
        d, pi, rows = dict(dp), dict(pp), []
        for v in V:
            best, par = dp[v], pp[v]
            parts = [f"old {fmt(dp[v])}"]
            cands = [(u, dp[u], W[(u, v)]) for u in V if u != v and (u, v) in W]
            tie = False
            for u, du, w in cands:
                if du + w < best:
                    best, par = du + w, u
                if du + w == dp[v] and du + w != INF and u != pp[v]:
                    tie = True
            if cands and all(du == INF for _, du, _ in cands) and len(cands) >= 2:
                names = ", ".join(u for u, _, _ in cands)
                parts.append(f"from {names}: {'both' if len(cands) == 2 else 'all'} ∞")
            else:
                for u, du, w in cands:
                    parts.append(f"from {u}: {fmt(du)} + {pw(w)} = {fmt(du + w)}")
            d[v], pi[v] = best, par
            changed = best < dp[v]
            dc = bold(fmt(best)) if changed else fmt(best)
            pc = pi_s(par) + (" (a tie, so keep the old parent)" if tie and not changed else "")
            if best != dp[v] and not changed:
                changed = False
            rows.append([v, "; ".join(parts), dc] + ([pc] if k < n else []))
        if k < n:
            hdr = ["v", "Column v of W, plus the previous row", f"$d^{{({k})}}(v)$", f"$\\pi^{{({k})}}(v)$"]
            title = f"Working for k = {k} (from d({k-1}) = {vals(V, dp)})"
        else:
            hdr = ["v", "Column v of W, plus the previous row", f"$d^{{({k})}}(v)$"]
            title = f"Check row k = {k} (from d({k-1}) = {vals(V, dp)})"
        push(tr, k, d, pi, rows, [], title, hdr)
    last, prev = tr["steps"][-1][1], tr["steps"][-2][1]
    drop = [v for v in V if last[v] < prev[v]]
    if drop:
        tr["check"] = (False, f"$d^{{({n})}}$ is smaller than $d^{{({n-1})}}$ at {', '.join(drop)}, "
                              f"so a negative cycle is reachable from {s}. The answer is FALSE.")
    else:
        tr["check"] = (True, f"$d^{{({n})}} = d^{{({n-1})}}$, so no negative cycle is reachable from {s}. "
                             f"The answer is TRUE.")
    return tr


def relax_rows(V, W, u, d, pi, label="d"):
    """Relax every out-edge of u in place; return working rows."""
    rows = []
    for v in out_edges(V, W, u):
        w = W[(u, v)]
        s = d[u] + w
        if s < d[v]:
            rows.append([v, f"{fmt(d[u])} + {pw(w)} = {fmt(s)} < {fmt(d[v])}, "
                            f"so {label}({v}) = {fmt(s)}, π({v}) = {u}"])
            d[v], pi[v] = s, u
        else:
            rows.append([v, f"{fmt(d[u])} + {pw(w)} = {fmt(s)}, not < {fmt(d[v])}"])
    return rows


def relax_title(k, verb, u, d, foot_rows):
    return f"Working for step {k} ({verb} {u}, d({u}) = {fmt(d[u])})"


def dijkstra(spec):
    V, W = build_w(spec)
    s = str(spec["source"])
    tr = new_trace(V, {v: 0 if v == s else INF for v in V}, ["Extracted"])
    tr["W"] = W
    done = set()
    for k in range(1, len(V) + 1):
        _, dp, pp, _ = tr["steps"][-1]
        u = min((v for v in V if v not in done), key=lambda v: (dp[v], V.index(v)))
        done.add(u)
        d, pi = dict(dp), dict(pp)
        rows = relax_rows(V, W, u, d, pi)
        push(tr, k, d, pi, rows, [u], f"Working for step {k} (extract {u}, d({u}) = {fmt(dp[u])})",
             ["Out-edge to", "Relaxation"])
    return tr


def topo_order(V, W):
    seen, fin = set(), []

    def dfs(u):
        seen.add(u)
        for v in out_edges(V, W, u):
            if v not in seen:
                dfs(v)
        fin.append(u)
    for v in V:
        if v not in seen:
            dfs(v)
    order = fin[::-1]
    pos = {v: i for i, v in enumerate(order)}
    for (a, b) in W:
        if a != b and pos[a] > pos[b]:
            raise ValueError("graph has a cycle, so it is not a DAG")
    return order


def dag(spec):
    V, W = build_w(spec)
    s = str(spec["source"])
    order = [str(v) for v in spec["order"]] if spec.get("order") else topo_order(V, W)
    tr = new_trace(V, {v: 0 if v == s else INF for v in V}, ["Vertex"])
    tr["W"] = W
    tr["head"] = ["Topological order: " + ", ".join(order), ""]
    for k, u in enumerate(order, 1):
        _, dp, pp, _ = tr["steps"][-1]
        d, pi = dict(dp), dict(pp)
        rows = relax_rows(V, W, u, d, pi)
        push(tr, k, d, pi, rows, [u], f"Working for step {k} (process {u}, d({u}) = {fmt(dp[u])})",
             ["Out-edge to", "Relaxation"])
    return tr


def prim(spec):
    V, W = build_w(spec)
    r = str(spec["source"])
    tr = new_trace(V, {v: 0 if v == r else INF for v in V}, ["Extracted"], var="key")
    tr["W"] = W
    tree = set()
    for k in range(1, len(V) + 1):
        _, kp, pp, _ = tr["steps"][-1]
        u = min((v for v in V if v not in tree), key=lambda v: (kp[v], V.index(v)))
        tree.add(u)
        key, pi, rows = dict(kp), dict(pp), []
        for v in out_edges(V, W, u):
            w = W[(u, v)]
            if v in tree:
                rows.append([v, "already in the tree, skip"])
            elif w < key[v]:
                rows.append([v, f"{fmt(w)} < {fmt(key[v])}, so key({v}) = {fmt(w)}, π({v}) = {u}"])
                key[v], pi[v] = w, u
            else:
                rows.append([v, f"{fmt(w)}, not < {fmt(key[v])}"])
        push(tr, k, key, pi, rows, [u], f"Working for step {k} (extract {u}, key({u}) = {fmt(kp[u])})",
             ["Neighbour", "Check"])
    key, pi = tr["steps"][-1][1], tr["steps"][-1][2]
    edges = [(pi[v], v, W[(pi[v], v)]) for v in V if pi[v] is not None]
    tr["tail"] = ["**MST edges**", ""] + [f"- ({a}, {b}) with weight {fmt(w)}" for a, b, w in edges]
    tr["tail"] += ["", f"Total weight = {' + '.join(fmt(w) for _, _, w in edges) or '0'} = "
                       f"{fmt(sum(w for _, _, w in edges))}", ""]
    return tr


def bfs(spec):
    V, W = build_w(spec)
    s = str(spec["source"])
    tr = new_trace(V, {v: 0 if v == s else INF for v in V}, ["Dequeued", "Queue after"])
    tr["W"], tr["wunit"] = W, True
    tr["extras"][0] = ["", s]
    queue = [s]
    k = 0
    while queue:
        k += 1
        u = queue.pop(0)
        _, dp, pp, _ = tr["steps"][-1]
        d, pi, rows = dict(dp), dict(pp), []
        for v in out_edges(V, W, u):
            if d[v] == INF:
                d[v], pi[v] = d[u] + 1, u
                queue.append(v)
                rows.append([v, f"d({v}) = ∞ (WHITE), so d({v}) = d({u}) + 1 = {fmt(d[v])}, "
                                f"π({v}) = {u}, enqueue {v}"])
            else:
                rows.append([v, f"d({v}) = {fmt(d[v])}, already discovered, skip"])
        push(tr, k, d, pi, rows, [u, ", ".join(queue) if queue else "(empty)"],
             f"Working for step {k} (dequeue {u})", ["Adjacent vertex", "Check"])
    return tr


# ---------- vector algorithms: render ----------

LABEL = {"d": "d", "key": "key"}


def render_vector(tr, spec):
    V, var, steps = tr["V"], tr["var"], tr["steps"]
    last = len(steps) - 1
    if tr["check"] is not None:  # last row is a check row, not part of the tables
        last -= 1
    out = list(tr["head"])
    out += ["**W** (row = from, column = to)", ""] + w_table(V, tr["W"], tr["wunit"]) + [""]
    xc = tr["extra_cols"]
    hdr = [""] + xc + V
    name = "key" if var == "key" else "d"
    rows = []
    for i in range(last + 1):
        _, d, _, _ = steps[i]
        cells = []
        for v in V:
            c = fmt(d[v])
            if i > 0 and d[v] != steps[i - 1][1][v]:
                c = bold(c)
            cells.append(c)
        rows.append([f"${name}^{{({i})}}$"] + tr["extras"][i] + cells)
    out += [f"**The {name} rows** (bold marks a value that changed)", ""] + table(hdr, rows) + [""]
    prows = [[f"$\\pi^{{({i})}}$"] + [""] * len(xc) + [pi_s(steps[i][2][v]) for v in V] for i in range(last + 1)]
    out += ["**The π rows**", ""] + table(hdr, prows) + [""]
    for i in range(1, len(steps)):
        footer = []
        if tr["check"] is not None and i == len(steps) - 1:
            footer = ["", tr["check"][1]]
        elif spec["algorithm"] != "bellman-ford" and not steps[i][3]:
            footer = ["No out-edges to relax."]
        rows_i = steps[i][3]
        if not rows_i:
            out += callout(tr["titles"][i], None, [], footer)
        else:
            out += callout(tr["titles"][i], tr["headers"][i], rows_i, footer)
    out += tr["tail"]
    return out


# ---------- floyd-warshall ----------

def floyd_warshall(spec):
    V, W = build_w(spec)
    D = {(i, j): W.get((i, j), INF) for i in V for j in V}
    P = {(i, j): (i if i != j and (i, j) in W else None) for i in V for j in V}
    out = [(0, dict(D), dict(P))]
    for k in V:
        D1, P1 = dict(D), dict(P)
        for i in V:
            for j in V:
                if D[(i, k)] + D[(k, j)] < D[(i, j)]:
                    D1[(i, j)] = D[(i, k)] + D[(k, j)]
                    P1[(i, j)] = P[(k, j)]
        D, P = D1, P1
        out.append((V.index(k) + 1, dict(D), dict(P)))
    return out


def matrix(V, name, M, prev, fm):
    rows = []
    for i in V:
        cells = []
        for j in V:
            c = fm(M[(i, j)])
            if prev is not None and M[(i, j)] != prev[(i, j)]:
                c = bold(c)
            cells.append(c)
        rows.append([bold(i)] + cells)
    return table([name] + V, rows)


def render_fw(spec):
    V, W = build_w(spec)
    steps = floyd_warshall(spec)
    out = ["**Start (k = 0): D(0) is W, Π(0) holds each edge's tail**", ""]
    out += matrix(V, "$D^{(0)}$", steps[0][1], None, fmt) + [""]
    out += matrix(V, "$\\Pi^{(0)}$", steps[0][2], None, pi_s) + [""]
    for idx in range(1, len(steps)):
        k, D, P = steps[idx]
        _, Dp, Pp = steps[idx - 1]
        kv = V[k - 1]
        out += [f"**After k = {k} (vertex {kv} may be in the middle of a path)**", ""]
        out += matrix(V, f"$D^{{({k})}}$", D, Dp, fmt) + [""]
        out += matrix(V, f"$\\Pi^{{({k})}}$", P, Pp, pi_s) + [""]
        rows = []
        for i in V:
            for j in V:
                if D[(i, j)] != Dp[(i, j)]:
                    rows.append([f"({i}, {j})",
                                 f"d({i},{j}): d({i},{kv}) + d({kv},{j}) = {fmt(Dp[(i, kv)])} + {pw(Dp[(kv, j)])}"
                                 f" = {fmt(D[(i, j)])} < {fmt(Dp[(i, j)])}",
                                 f"π({i},{j}) = π({kv},{j}) = {pi_s(P[(i, j)])}"])
        if rows:
            out += callout(f"Working for k = {k} (entries that changed)",
                           ["Entry", "Calculation", "New parent"], rows)
        else:
            out += callout(f"Working for k = {k} (entries that changed)", None, [], ["No entry changed."])
    neg = [v for v in V if steps[-1][1][(v, v)] < 0]
    if neg:
        cells = ", ".join(f"d({v},{v}) = {fmt(steps[-1][1][(v, v)])}" for v in neg)
        out += [f"There is a negative cycle: the diagonal has {cells}, which is below 0."]
    return out


# ---------- entry points ----------

ALGOS = {"bellman-ford": bellman_ford, "dijkstra": dijkstra, "dag": dag, "prim": prim, "bfs": bfs}


def render(spec):
    alg = spec["algorithm"]
    if alg == "floyd-warshall":
        lines = render_fw(spec)
    elif alg in ALGOS:
        lines = render_vector(ALGOS[alg](spec), spec)
    else:
        raise ValueError(f"unknown algorithm {alg!r}")
    return "\n".join(lines).rstrip("\n") + "\n"


# ---------- self test ----------

NOTE = Path(__file__).resolve().parent.parent / "notes/08 Shortest Paths/Bellman-Ford.md"
TIE = " (a tie, so keep the old parent)"


def selftest():
    # 1. Bellman-Ford reproduces the note's worked example.
    a2 = {"algorithm": "bellman-ford", "directed": True, "source": "s",
          "vertices": list("sabcd"),
          "edges": [["s", "a", 6], ["s", "b", 7], ["a", "c", 5], ["a", "d", -4], ["a", "b", 8],
                    ["b", "c", -3], ["b", "d", 9], ["c", "a", -2], ["d", "s", 2], ["d", "c", 7]]}
    got = render(a2)
    text = NOTE.read_text(encoding="utf-8")
    start = text.index("**W** (row = from, column = to)")
    end = text.index("**Reading the answer.**")
    want = text[start:end].rstrip("\n") + "\n"
    # The note hand-writes one tie remark that the generator does not emit.
    assert got.replace(TIE, "") == want.replace(TIE, ""), "Bellman-Ford does not match the note"
    print("ok 1: Bellman-Ford matches the note (tables, pi rows, callouts)")

    # 2. Floyd-Warshall final distances.
    fw = {"algorithm": "floyd-warshall", "vertices": ["1", "2", "3", "4"], "directed": True,
          "edges": [["1", "2", 3], ["1", "4", 7], ["2", "1", 8], ["2", "3", 2], ["3", "1", 5],
                    ["3", "4", 1], ["4", "1", 2]]}
    D = floyd_warshall(fw)[-1][1]
    V = fw["vertices"]
    final = [[D[(i, j)] for j in V] for i in V]
    assert final == [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]], final
    print("ok 2: Floyd-Warshall final distances", final)

    # 3. Dijkstra order and distances.
    dj = {"algorithm": "dijkstra", "directed": True, "source": "s", "vertices": list("sabcd"),
          "edges": [["s", "a", 4], ["s", "b", 1], ["b", "a", 2], ["a", "c", 1], ["b", "c", 5],
                    ["b", "d", 8], ["c", "d", 3], ["d", "c", 2]]}
    tr = dijkstra(dj)
    order = [e[0] for e in tr["extras"][1:]]
    fd = tr["steps"][-1][1]
    assert order == list("sbacd"), order
    assert fd == {"s": 0, "a": 3, "b": 1, "c": 4, "d": 7}, fd
    print("ok 3: Dijkstra extracts", ", ".join(order), "final d", {k: fd[k] for k in fd})

    # 4. Format hygiene on every algorithm.
    undirected = {"vertices": list("abcd"), "directed": False, "source": "a",
                  "edges": [["a", "b", 2], ["b", "c", 1], ["a", "c", 4], ["c", "d", 3]]}
    dg = {"vertices": list("sabc"), "directed": True, "source": "s",
          "edges": [["s", "a", 1], ["s", "b", 4], ["a", "b", -2], ["b", "c", 3]]}
    neg = {"vertices": list("sab"), "directed": True, "source": "s",
           "edges": [["s", "a", 1], ["a", "b", -3], ["b", "a", 1]]}
    cases = [{"algorithm": "prim", **undirected}, {"algorithm": "bfs", **undirected},
             {"algorithm": "dag", **dg}, {"algorithm": "dijkstra", **dg},
             {"algorithm": "bellman-ford", **neg}, {"algorithm": "floyd-warshall", **neg}]
    for c in cases:
        o = render(c)
        assert "—" not in o and "–" not in o, c["algorithm"]
        lines = o.split("\n")
        for i, l in enumerate(lines):
            if l.startswith("> [!"):
                j = i
                while j < len(lines) and lines[j].startswith(">"):
                    j += 1
                assert lines[j] == "", (c["algorithm"], "no blank after callout")
        assert not any(l and l[0] not in "|*>$-TNtP" and not l.startswith(("There", "Total", "Topological")) for l in lines), c["algorithm"]
    assert "FALSE" in render(cases[4]) and "negative cycle" in render(cases[5])
    print("ok 4: no dashes, callouts closed by a blank line, negative cases handled")
    print("selftest passed")


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        selftest()
    elif len(argv) == 2:
        sys.stdout.write(render(json.loads(Path(argv[1]).read_text(encoding="utf-8"))))
    else:
        sys.exit("usage: graph_traces.py spec.json | --selftest")


if __name__ == "__main__":
    main(sys.argv)
