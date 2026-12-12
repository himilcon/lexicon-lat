"""Nova Vulgata (Bibliorum Sacrorum nova vulgata editio, editio typica altera, 1986) para o leitor do Lexicon.

Fonte: o texto publicado pela Santa Sé em https://www.vatican.va/archive/bible/nova_vulgata/ , tal como
baixado e dividido em versículos pelo projeto DocCat (https://github.com/zcla/doccat, pasta
html/biblia/vatican_lt, páginas obtidas do vatican.va em 30/07/2023, com correções de marcação
documentadas em powershell/biblia/vatican.va/lt/02fixdownload.ps1 e 04fixjson.ps1). O prólogo do
Eclesiástico e os títulos dos cinco livros do Saltério, que o DocCat omite, vêm das mesmas páginas do
vatican.va guardadas em 02fixdownload.json.
"""
import html as H
import json
import os
import re

OBRA = "nova-vulgata"
MAX_WORDS = 40000

# código do DocCat → (sigla da Nova Vulgata, título latino, nome em português, seção)
VT, NT = "Vetus Testamentum", "Novum Testamentum"
LIVROS = [
    ("Gn", "Gn", "Liber Genesis", "Gênesis", "Pentateuco"),
    ("Ex", "Ex", "Liber Exodus", "Êxodo", "Pentateuco"),
    ("Lv", "Lv", "Liber Leviticus", "Levítico", "Pentateuco"),
    ("Nm", "Nm", "Liber Numeri", "Números", "Pentateuco"),
    ("Dt", "Dt", "Liber Deuteronomii", "Deuteronômio", "Pentateuco"),
    ("Js", "Ios", "Liber Iosue", "Josué", "Livros históricos"),
    ("Jz", "Idc", "Liber Iudicum", "Juízes", "Livros históricos"),
    ("Rt", "Rt", "Liber Ruth", "Rute", "Livros históricos"),
    ("1Sm", "1 Sm", "Liber I Samuelis", "1 Samuel", "Livros históricos"),
    ("2Sm", "2 Sm", "Liber II Samuelis", "2 Samuel", "Livros históricos"),
    ("1Rs", "1 Rg", "Liber I Regum", "1 Reis", "Livros históricos"),
    ("2Rs", "2 Rg", "Liber II Regum", "2 Reis", "Livros históricos"),
    ("1Cr", "1 Par", "Liber I Paralipomenon", "1 Crônicas", "Livros históricos"),
    ("2Cr", "2 Par", "Liber II Paralipomenon", "2 Crônicas", "Livros históricos"),
    ("Esd", "Esd", "Liber Esdrae", "Esdras", "Livros históricos"),
    ("Ne", "Ne", "Liber Nehemiae", "Neemias", "Livros históricos"),
    ("Tb", "Tb", "Liber Thobis", "Tobias", "Livros históricos"),
    ("Jt", "Idt", "Liber Iudith", "Judite", "Livros históricos"),
    ("Est", "Est", "Liber Esther", "Ester", "Livros históricos"),
    ("Jó", "Iob", "Liber Iob", "Jó", "Livros sapienciais"),
    ("Sl", "Ps", "Liber Psalmorum", "Salmos", "Livros sapienciais"),
    ("Pr", "Prv", "Liber Proverbiorum", "Provérbios", "Livros sapienciais"),
    ("Ecl", "Eccle", "Liber Ecclesiastes", "Eclesiastes", "Livros sapienciais"),
    ("Ct", "Ct", "Canticum Canticorum", "Cântico dos Cânticos", "Livros sapienciais"),
    ("Sb", "Sap", "Liber Sapientiae", "Sabedoria", "Livros sapienciais"),
    ("Eclo", "Sir", "Liber Ecclesiasticus", "Eclesiástico (Sirácida)", "Livros sapienciais"),
    ("Is", "Is", "Liber Isaiae", "Isaías", "Livros proféticos"),
    ("Jr", "Ier", "Liber Ieremiae", "Jeremias", "Livros proféticos"),
    ("Lm", "Lam", "Lamentationes", "Lamentações", "Livros proféticos"),
    ("Br", "Bar", "Liber Baruch", "Baruc", "Livros proféticos"),
    ("Ez", "Ez", "Prophetia Ezechielis", "Ezequiel", "Livros proféticos"),
    ("Dn", "Dn", "Prophetia Danielis", "Daniel", "Livros proféticos"),
    ("Os", "Os", "Prophetia Osee", "Oseias", "Livros proféticos"),
    ("Jl", "Ioel", "Prophetia Ioel", "Joel", "Livros proféticos"),
    ("Am", "Am", "Prophetia Amos", "Amós", "Livros proféticos"),
    ("Ab", "Abd", "Prophetia Abdiae", "Abdias", "Livros proféticos"),
    ("Jn", "Ion", "Prophetia Ionae", "Jonas", "Livros proféticos"),
    ("Mq", "Mi", "Prophetia Michaeae", "Miqueias", "Livros proféticos"),
    ("Na", "Na", "Prophetia Nahum", "Naum", "Livros proféticos"),
    ("Hab", "Hab", "Prophetia Habacuc", "Habacuc", "Livros proféticos"),
    ("Sf", "So", "Prophetia Sophoniae", "Sofonias", "Livros proféticos"),
    ("Ag", "Agg", "Prophetia Aggaei", "Ageu", "Livros proféticos"),
    ("Zc", "Zac", "Prophetia Zachariae", "Zacarias", "Livros proféticos"),
    ("Ml", "Mal", "Prophetia Malachiae", "Malaquias", "Livros proféticos"),
    ("1Mc", "1 Mac", "Liber I Maccabaeorum", "1 Macabeus", "Livros históricos"),
    ("2Mc", "2 Mac", "Liber II Maccabaeorum", "2 Macabeus", "Livros históricos"),
    ("Mt", "Mt", "Evangelium secundum Matthaeum", "Mateus", "Evangelhos"),
    ("Mc", "Mc", "Evangelium secundum Marcum", "Marcos", "Evangelhos"),
    ("Lc", "Lc", "Evangelium secundum Lucam", "Lucas", "Evangelhos"),
    ("Jo", "Io", "Evangelium secundum Ioannem", "João", "Evangelhos"),
    ("At", "Act", "Actus Apostolorum", "Atos dos Apóstolos", "Atos dos Apóstolos"),
    ("Rm", "Rom", "Epistula ad Romanos", "Romanos", "Epístolas de São Paulo"),
    ("1Cor", "1 Cor", "Epistula I ad Corinthios", "1 Coríntios", "Epístolas de São Paulo"),
    ("2Cor", "2 Cor", "Epistula II ad Corinthios", "2 Coríntios", "Epístolas de São Paulo"),
    ("Gl", "Gal", "Epistula ad Galatas", "Gálatas", "Epístolas de São Paulo"),
    ("Ef", "Eph", "Epistula ad Ephesios", "Efésios", "Epístolas de São Paulo"),
    ("Fl", "Phil", "Epistula ad Philippenses", "Filipenses", "Epístolas de São Paulo"),
    ("Cl", "Col", "Epistula ad Colossenses", "Colossenses", "Epístolas de São Paulo"),
    ("1Ts", "1 Thes", "Epistula I ad Thessalonicenses", "1 Tessalonicenses", "Epístolas de São Paulo"),
    ("2Ts", "2 Thes", "Epistula II ad Thessalonicenses", "2 Tessalonicenses", "Epístolas de São Paulo"),
    ("1Tm", "1 Tim", "Epistula I ad Timotheum", "1 Timóteo", "Epístolas de São Paulo"),
    ("2Tm", "2 Tim", "Epistula II ad Timotheum", "2 Timóteo", "Epístolas de São Paulo"),
    ("Tt", "Tit", "Epistula ad Titum", "Tito", "Epístolas de São Paulo"),
    ("Fm", "Phlm", "Epistula ad Philemonem", "Filêmon", "Epístolas de São Paulo"),
    ("Hb", "Hebr", "Epistula ad Hebraeos", "Hebreus", "Epístolas de São Paulo"),
    ("Tg", "Iac", "Epistula Iacobi", "Tiago", "Epístolas católicas"),
    ("1Pd", "1 Pt", "Epistula I Petri", "1 Pedro", "Epístolas católicas"),
    ("2Pd", "2 Pt", "Epistula II Petri", "2 Pedro", "Epístolas católicas"),
    ("1Jo", "1 Io", "Epistula I Ioannis", "1 João", "Epístolas católicas"),
    ("2Jo", "2 Io", "Epistula II Ioannis", "2 João", "Epístolas católicas"),
    ("3Jo", "3 Io", "Epistula III Ioannis", "3 João", "Epístolas católicas"),
    ("Jd", "Iud", "Epistula Iudae", "Judas", "Epístolas católicas"),
    ("Ap", "Ap", "Apocalypsis Ioannis", "Apocalipse", "Apocalipse"),
]
NT_INI = "Mt"
SALTERIO = {1: "Liber I (Psalmi 1–41)", 42: "Liber II (Psalmi 42–72)", 73: "Liber III (Psalmi 73–89)",
            90: "Liber IV (Psalmi 90–106)", 107: "Liber V (Psalmi 107–150)"}


def slug(sigla):
    return sigla.lower().replace(" ", "")


def _verses(path):
    s = open(path, encoding="utf-8").read()
    out = []
    for lab, txt in re.findall(r'<span class="versiculo"><sup>([^<]*)</sup>(.*?)</span>', s, re.S):
        txt = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", txt))).strip()
        out.append((lab.strip(), txt))
    return out


def _prologo_sirach(src):
    """prólogo do Eclesiástico, das páginas do vatican.va guardadas pelo DocCat"""
    p = os.path.join(src, "..", "..", "..", "powershell", "biblia", "vatican.va", "lt", "02fixdownload.json")
    p = os.path.normpath(p)
    if not os.path.exists(p):
        return None
    d = json.load(open(p, encoding="utf-8-sig"))
    h = [b for b in d["conteudo"] if b["id"] == "ecclesiasticus"][0]["metadata"]["html"]
    i = h.find("Cum multa nobis")
    j = h.find('name="1"', i)
    seg = h[i:j]
    seg = seg[: seg.rfind("</p>")]
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", seg))).strip()


def _caps(src, code):
    base = os.path.join(src, code)
    dirs = [d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))]
    if not dirs:                       # livro de um só capítulo (Abd, 2-3 Io, Iud)
        return [(1, _verses(os.path.join(base, "index.html")))]
    return sorted(((int(d), _verses(os.path.join(base, d, "index.html"))) for d in dirs), key=lambda x: x[0])


def _nw(caps):
    return sum(len(re.findall(r"[A-Za-z]+", t)) for _, vs in caps for _, t in vs)


def works(src):
    out = []
    secao = VT
    for code, sig, la, pt, cat in LIVROS:
        if code == NT_INI:
            secao = NT
        caps = _caps(src, code)
        if code == "Eclo":
            pro = _prologo_sirach(src)
            if pro:
                caps = [(0, [("", pro)])] + caps
        total = _nw(caps)
        n = max(1, -(-total // MAX_WORDS))
        target = total / n
        chunks, cur, acc = [], [], 0
        for c in caps:
            w = _nw([c])
            if cur and acc + w / 2 > target * (len(chunks) + 1):
                chunks.append(cur)
                cur = []
            cur.append(c)
            acc += w
        chunks.append(cur)
        for k, cs in enumerate(chunks):
            a, b = cs[0][0], cs[-1][0]
            un = "Ps." if code == "Sl" else "c."
            rng = (f"{un} {a}" if a == b else f"{un.replace('.', 'ss.') if code == 'Sl' else 'cc.'} {a}–{b}") if len(chunks) > 1 else ""
            parte = f" ({k + 1}/{len(chunks)})" if len(chunks) > 1 else ""
            wid = f"vulgata-{slug(sig)}" + (f"-c{max(a, 1):03d}" if len(chunks) > 1 else "")
            out.append({
                "id": wid, "tipo": "vulgata", "grupo": "vulgata", "obra": OBRA,
                "pars": sig, "parsLa": la, "parsPt": pt, "qmin": a, "qmax": b, "tratado": cat + parte,
                "secao": secao, "caps": cs, "livroCod": code,
                "autor": "Bíblia", "autorLa": "Biblia Sacra",
                "titulo": f"{pt}{', ' + rng if rng else ''}", "tituloLa": f"{la}{', ' + rng if rng else ''}",
                "cts": "", "edicao": "Nova Vulgata Bibliorum Sacrorum editio, editio typica altera (Libreria Editrice Vaticana, 1986), "
                                     "texto publicado em vatican.va.",
                "edicaoCurta": "Nova Vulgata", "referencia": "capítulo,versículo", "exemploRef": f"{sig} {max(a, 1)},1",
                "notaEdicao": "Os números à margem são os versículos. Cite como Gn 1,1 ou Io 3,16 (siglas da Nova Vulgata ou "
                              "abreviaturas em português: Jo 3,16, Sl 23). Versículos entre parênteses, como (23), estão "
                              "omitidos na Nova Vulgata.",
                "descricao": f"{la} ({pt}), na Nova Vulgata.",
                "rotPartes": "Salmos" if code == "Sl" else "Capítulos", "obraTitulo": "Nova Vulgata",
                "fonteTexto": {"nome": "vatican.va, Nova Vulgata (via DocCat, zcla/doccat)",
                               "url": "https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_index_lt.html",
                               "licenca": "texto da Libreria Editrice Vaticana, © LEV; ver LICENSE-DATA.md"}})
    return out


def build_vulgata(work, doc):
    ps = work["livroCod"] == "Sl"
    for c, verses in work["caps"]:
        if ps and c in SALTERIO:
            doc.heading(f"liber{c}", SALTERIO[c], SALTERIO[c].split(" (")[0].replace("Liber ", "L. "), 1)
        if c == 0:
            doc.heading("prol", "Prologus", "Prol.", 0)
        else:
            doc.heading(str(c), f"Psalmus {c}" if ps else f"Caput {c}", str(c), 0)
        for lab, txt in verses:
            if lab == "-" and c == 1 and work["livroCod"] == "Nm":
                lab = "1"
            doc.para()
            if lab and lab != "-":
                doc.mark({"s": f"{c if c else 'prol'}.{lab.strip('()')}", "d": lab})
            if txt:
                doc.text(txt)
            doc.close()
