"""Análise por paradigma para formas que não estão nas análises do Morpheus.

As análises do Diogenes cobrem só as formas atestadas no corpus clássico (PHI); formas regulares mas raras
nesse corpus (ascenderunt, comederunt, filiabus) ficam de fora. Para uma forma desconhecida, procuramos
outra forma do mesmo paradigma que esteja nas análises (mesmo radical, outra terminação) e, se a encontramos
com a análise esperada, atribuímos à forma desconhecida o lema dela e a análise da sua própria terminação.
O resultado é marcado como inferido ("infer"), e o leitor o apresenta assim.
"""

V = {}   # família → {terminação: análise}
P = "pres ind act"
V["a"] = {"o": "pres ind act 1st sg", "as": "pres ind act 2nd sg", "at": "pres ind act 3rd sg", "amus": "pres ind act 1st pl",
          "atis": "pres ind act 2nd pl", "ant": "pres ind act 3rd pl", "abam": "imperf ind act 1st sg", "abat": "imperf ind act 3rd sg",
          "abant": "imperf ind act 3rd pl", "abo": "fut ind act 1st sg", "abis": "fut ind act 2nd sg", "abit": "fut ind act 3rd sg",
          "abimus": "fut ind act 1st pl", "abitis": "fut ind act 2nd pl", "abunt": "fut ind act 3rd pl", "em": "pres subj act 1st sg",
          "es": "pres subj act 2nd sg", "et": "pres subj act 3rd sg", "emus": "pres subj act 1st pl", "etis": "pres subj act 2nd pl",
          "ent": "pres subj act 3rd pl", "arem": "imperf subj act 1st sg", "aret": "imperf subj act 3rd sg", "arent": "imperf subj act 3rd pl",
          "are": "pres inf act", "ari": "pres inf pass", "atur": "pres ind pass 3rd sg", "antur": "pres ind pass 3rd pl",
          "abatur": "imperf ind pass 3rd sg", "abantur": "imperf ind pass 3rd pl", "abitur": "fut ind pass 3rd sg",
          "abuntur": "fut ind pass 3rd pl", "etur": "pres subj pass 3rd sg", "entur": "pres subj pass 3rd pl",
          "aretur": "imperf subj pass 3rd sg", "arentur": "imperf subj pass 3rd pl", "ate": "pres imperat act 2nd pl",
          "ans": "pres part masc/fem/neut nom sg", "antis": "pres part masc/fem/neut gen sg", "antem": "pres part masc/fem acc sg",
          "antes": "pres part masc/fem nom/acc pl", "antium": "pres part masc/fem/neut gen pl", "antibus": "pres part masc/fem/neut dat/abl pl",
          "andi": "gerundive neut gen sg", "ando": "gerundive neut abl sg", "andum": "gerundive neut acc sg",
          "avit": "perf ind act 3rd sg", "averunt": "perf ind act 3rd pl", "avi": "perf ind act 1st sg", "avisti": "perf ind act 2nd sg",
          "avimus": "perf ind act 1st pl", "avistis": "perf ind act 2nd pl", "averat": "plup ind act 3rd sg", "averant": "plup ind act 3rd pl",
          "avisset": "plup subj act 3rd sg", "avissent": "plup subj act 3rd pl", "averit": "futperf ind act 3rd sg",
          "averint": "futperf ind act 3rd pl", "avisse": "perf inf act"}
V["e"] = {"eo": "pres ind act 1st sg", "es": "pres ind act 2nd sg", "et": "pres ind act 3rd sg", "emus": "pres ind act 1st pl",
          "etis": "pres ind act 2nd pl", "ent": "pres ind act 3rd pl", "ebam": "imperf ind act 1st sg", "ebat": "imperf ind act 3rd sg",
          "ebant": "imperf ind act 3rd pl", "ebo": "fut ind act 1st sg", "ebit": "fut ind act 3rd sg", "ebunt": "fut ind act 3rd pl",
          "eam": "pres subj act 1st sg", "eas": "pres subj act 2nd sg", "eat": "pres subj act 3rd sg", "eamus": "pres subj act 1st pl",
          "eatis": "pres subj act 2nd pl", "eant": "pres subj act 3rd pl", "erem": "imperf subj act 1st sg", "eret": "imperf subj act 3rd sg",
          "erent": "imperf subj act 3rd pl", "ere": "pres inf act", "eri": "pres inf pass", "etur": "pres ind pass 3rd sg",
          "entur": "pres ind pass 3rd pl", "ebatur": "imperf ind pass 3rd sg", "ebitur": "fut ind pass 3rd sg", "eatur": "pres subj pass 3rd sg",
          "eantur": "pres subj pass 3rd pl", "ete": "pres imperat act 2nd pl", "ens": "pres part masc/fem/neut nom sg",
          "entis": "pres part masc/fem/neut gen sg", "entem": "pres part masc/fem acc sg", "entes": "pres part masc/fem nom/acc pl",
          "entium": "pres part masc/fem/neut gen pl", "entibus": "pres part masc/fem/neut dat/abl pl", "endi": "gerundive neut gen sg",
          "endo": "gerundive neut abl sg", "endum": "gerundive neut acc sg"}
V["c"] = {"o": "pres ind act 1st sg", "is": "pres ind act 2nd sg", "it": "pres ind act 3rd sg", "imus": "pres ind act 1st pl",
          "itis": "pres ind act 2nd pl", "unt": "pres ind act 3rd pl", "ebam": "imperf ind act 1st sg", "ebat": "imperf ind act 3rd sg",
          "ebant": "imperf ind act 3rd pl", "am": "fut ind act 1st sg", "es": "fut ind act 2nd sg", "et": "fut ind act 3rd sg",
          "emus": "fut ind act 1st pl", "etis": "fut ind act 2nd pl", "ent": "fut ind act 3rd pl", "at": "pres subj act 3rd sg",
          "ant": "pres subj act 3rd pl", "amus": "pres subj act 1st pl", "atis": "pres subj act 2nd pl", "erem": "imperf subj act 1st sg",
          "eret": "imperf subj act 3rd sg", "erent": "imperf subj act 3rd pl", "ere": "pres inf act", "itur": "pres ind pass 3rd sg",
          "untur": "pres ind pass 3rd pl", "ebatur": "imperf ind pass 3rd sg", "etur": "fut ind pass 3rd sg", "entur": "fut ind pass 3rd pl",
          "atur": "pres subj pass 3rd sg", "antur": "pres subj pass 3rd pl", "eretur": "imperf subj pass 3rd sg", "ite": "pres imperat act 2nd pl",
          "ens": "pres part masc/fem/neut nom sg", "entis": "pres part masc/fem/neut gen sg", "entem": "pres part masc/fem acc sg",
          "entes": "pres part masc/fem nom/acc pl", "entium": "pres part masc/fem/neut gen pl", "entibus": "pres part masc/fem/neut dat/abl pl",
          "endi": "gerundive neut gen sg", "endo": "gerundive neut abl sg", "endum": "gerundive neut acc sg"}
V["i"] = {"io": "pres ind act 1st sg", "is": "pres ind act 2nd sg", "it": "pres ind act 3rd sg", "imus": "pres ind act 1st pl",
          "itis": "pres ind act 2nd pl", "iunt": "pres ind act 3rd pl", "iebam": "imperf ind act 1st sg", "iebat": "imperf ind act 3rd sg",
          "iebant": "imperf ind act 3rd pl", "iam": "fut ind act 1st sg", "ies": "fut ind act 2nd sg", "iet": "fut ind act 3rd sg",
          "iemus": "fut ind act 1st pl", "ietis": "fut ind act 2nd pl", "ient": "fut ind act 3rd pl", "iat": "pres subj act 3rd sg",
          "iant": "pres subj act 3rd pl", "iamus": "pres subj act 1st pl", "iatis": "pres subj act 2nd pl", "itur": "pres ind pass 3rd sg",
          "iuntur": "pres ind pass 3rd pl", "iebatur": "imperf ind pass 3rd sg", "ietur": "fut ind pass 3rd sg", "ientur": "fut ind pass 3rd pl",
          "iatur": "pres subj pass 3rd sg", "iantur": "pres subj pass 3rd pl", "ite": "pres imperat act 2nd pl",
          "iens": "pres part masc/fem/neut nom sg", "ientis": "pres part masc/fem/neut gen sg", "ientem": "pres part masc/fem acc sg",
          "ientes": "pres part masc/fem nom/acc pl", "ientium": "pres part masc/fem/neut gen pl", "ientibus": "pres part masc/fem/neut dat/abl pl",
          "iendi": "gerundive neut gen sg", "iendo": "gerundive neut abl sg", "iendum": "gerundive neut acc sg"}
V["perf"] = {"i": "perf ind act 1st sg", "isti": "perf ind act 2nd sg", "it": "perf ind act 3rd sg", "imus": "perf ind act 1st pl",
             "istis": "perf ind act 2nd pl", "erunt": "perf ind act 3rd pl", "eram": "plup ind act 1st sg", "erat": "plup ind act 3rd sg",
             "eramus": "plup ind act 1st pl", "erant": "plup ind act 3rd pl", "issem": "plup subj act 1st sg", "isset": "plup subj act 3rd sg",
             "issemus": "plup subj act 1st pl", "issent": "plup subj act 3rd pl", "ero": "futperf ind act 1st sg",
             "erit": "futperf ind act 3rd sg", "erimus": "futperf ind act 1st pl", "eritis": "futperf ind act 2nd pl",
             "erint": "futperf ind act 3rd pl", "isse": "perf inf act"}
# famílias verbais: o tempo das formas de comparação tem de ser do mesmo sistema
SISTEMA = {"perf": ("perf", "plup", "futperf"), "a": ("pres", "imperf", "fut"), "e": ("pres", "imperf", "fut"),
           "c": ("pres", "imperf", "fut"), "i": ("pres", "imperf", "fut")}

N = {  # nominais: terminação → (caso número, gêneros possíveis)
    "1": {"a": "nom/abl sg", "ae": "gen/dat sg", "am": "acc sg", "as": "acc pl", "arum": "gen pl", "is": "dat/abl pl", "abus": "dat/abl pl"},
    "2": {"us": "nom sg", "i": "gen sg", "o": "dat/abl sg", "um": "acc sg", "os": "acc pl", "orum": "gen pl", "is": "dat/abl pl"},
    "2n": {"um": "nom/acc sg", "i": "gen sg", "o": "dat/abl sg", "a": "nom/acc pl", "orum": "gen pl", "is": "dat/abl pl"},
    "3": {"is": "gen sg", "i": "dat sg", "em": "acc sg", "e": "abl sg", "es": "nom/acc pl", "um": "gen pl", "ium": "gen pl",
          "ibus": "dat/abl pl"},
    "4": {"us": "nom/gen sg", "ui": "dat sg", "um": "acc sg", "u": "abl sg", "uum": "gen pl", "ibus": "dat/abl pl"},
    "5": {"es": "nom sg", "ei": "gen/dat sg", "em": "acc sg", "e": "abl sg", "erum": "gen pl", "ebus": "dat/abl pl"},
}
GEN = {"1": ("fem", "masc"), "2": ("masc",), "2n": ("neut",), "3": ("masc", "fem", "neut"), "4": ("masc", "fem"), "5": ("fem",)}
TEMPOS = ("pres", "imperf", "fut", "perf", "plup", "futperf")


def _toks(tag):
    return set(tag.replace("/", " ").split())


AMBIG = {("c", "am"): ["fut ind act 1st sg", "pres subj act 1st sg"], ("i", "iam"): ["fut ind act 1st sg", "pres subj act 1st sg"],
         ("perf", "erit"): ["futperf ind act 3rd sg", "perf subj act 3rd sg"], ("perf", "erint"): ["futperf ind act 3rd pl", "perf subj act 3rd pl"],
         ("perf", "erimus"): ["futperf ind act 1st pl", "perf subj act 1st pl"], ("perf", "eritis"): ["futperf ind act 2nd pl", "perf subj act 2nd pl"]}
PRESENTES = ("a", "e", "c", "i")
DISTINTIVAS = {f: {e for e, t in V[f].items() if not any(V[g].get(e) == t for g in PRESENTES if g != f)} for f in PRESENTES}
DISTINTIVAS["perf"] = set(V["perf"])
GEN_END = {("3", "es"): ("masc", "fem"), ("3", "em"): ("masc", "fem")}


def _verbal(form, M):
    cands = sorted(((len(e1), fam == "perf", fam, e1) for fam, ends in V.items() for e1 in ends
                    if form.endswith(e1) and len(form) - len(e1) >= 3), reverse=True)
    for _, _, fam, e1 in cands:
        ends = V[fam]
        stem = form[: -len(e1)]
        seen = {}
        for e2, t2 in ends.items():
            if e2 == e1:
                continue
            for lem, lid, m in M.get(stem + e2, ()):
                tm = m.split()
                if not any(t in SISTEMA[fam] for t in tm if t in TEMPOS) and any(t in TEMPOS for t in tm):
                    continue
                if _toks(t2) <= _toks(m):
                    seen.setdefault((lem, lid), set()).add(e2)
        ok = {k: v for k, v in seen.items() if len(v) >= 2 and v & DISTINTIVAS[fam]}
        if ok:
            best = max(ok, key=lambda k: len(ok[k]))
            return [(best[0], best[1], t + " infer") for t in AMBIG.get((fam, e1), [ends[e1]])]
    return []


def _nominal(form, M):
    cands = sorted(((len(e1), dec, e1) for dec, ends in N.items() for e1 in ends
                    if form.endswith(e1) and len(form) - len(e1) >= 3), reverse=True)
    for _, dec, e1 in cands:
        ends = N[dec]
        stem = form[: -len(e1)]
        allowed = GEN_END.get((dec, e1), GEN[dec])
        seen = {}
        for e2, cn in ends.items():
            if e2 == e1:
                continue
            for lem, lid, m in M.get(stem + e2, ()):
                tm = m.split()
                g = next((t for t in tm if t.split("/")[0] in ("masc", "fem", "neut")), None)
                if not g or not set(g.split("/")) & set(allowed):
                    continue
                if not _toks(cn) <= _toks(m) or any(t in ("ind", "subj", "imperat", "inf") for t in tm):
                    continue
                pre = " ".join(tm[: tm.index(g)])          # "perf part pass", "pres part", "" para nomes
                gg = "/".join(x for x in g.split("/") if x in allowed)
                k = (lem, lid, pre, gg)
                seen.setdefault(k, set()).add(e2)
        ok = {k: v for k, v in seen.items() if len(v) >= 2}
        if ok:
            lem, lid, pre, gg = max(ok, key=lambda k: len(ok[k]))
            return [(lem, lid, f"{pre + ' ' if pre else ''}{gg} {ends[e1]} infer")]
    return []


def inferir(form, M):
    f = form.lower()
    return _verbal(f, M) or _nominal(f, M)
