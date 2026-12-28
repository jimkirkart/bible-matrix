#!/usr/bin/env python3
"""Build the English versions of the reading view: BUILD/data/v/<version>/<book>.json.

    python3 tools/versions.py SOURCES SITE_DATA BUILD

SOURCES   folder with one folder per version, holding the USFM files of the eBible.org download <id>_usfm.zip
SITE_DATA the website's data folder (site/data), read for its verse numbers
BUILD     working folder of JSON files; pack it with tools/build.py

The reading view numbers its verses as the Hebrew and Greek texts do. Each output file gives, for every such verse, the
text of the version, as a string when the version uses the same number, or as a list of [the version's own number, text]
when it does not. A list also carries the verses that only the version has, beside the verse they follow. null means that
the version joins the verse to the one before it, and 0 that it joins the verse to the one after it. A verse that the
version does not contain is left out.

Brenton's Septuagint numbers and orders its verses as the Greek text does. septuagint_verses.json gives the number that
each of its verses has in English Bibles, wherever the two differ (null: English Bibles have no such verse). It rests on
STEPBible's table of versification traditions (TVTMS, CC BY 4.0, https://github.com/STEPBible/STEPBible-Data), compared
with the wording of the King James, American Standard and World English versions and corrected where the wording differs.

The JPS Tanakh 1917 and the American Standard New Testament are not built here: they are the English column of the
site's own data (site/data/text), and the reading view shows them from there. That column holds the words of the same
downloads (engjps and eng-asv) exactly as published, with no word changed or added; only the numbers of the verses are
left out of it.
"""
import collections, json, os, re, sys

VERSIONS = {'bsb': 'engbsb', 'web': 'eng-web', 'kjv': 'eng-kjv', 'asv': 'eng-asv', 'ylt': 'engylt', 'brenton': 'eng-Brenton'}
OT = dict(zip('Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split(),
              'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL'.split()))
NT = dict(zip('Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split(),
              'MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()))
ONLY = {'brenton': OT, 'asv': OT}
# Verses that the site's Greek text divides otherwise than English Bibles do.
SPLIT = {'2Cor.13.12': ['13.12', '13.13'], '2Cor.13.13': ['13.14'], 'Acts.19.40': ['19.40', '19.41'], 'Rom.16.24': ['16.24', '16.25', '16.26', '16.27']}
# Lines that are not Scripture text: file headers, headings, introductions, parallel references.
SKIP = re.compile(r'\\(id|ide|h|toc\d|toca\d|mt\d?|mte\d?|ms\d?|mr|s\d?|sr|r|sp|rem|ip|is\d?|im|ib|ili\d?|iot|io\d?|ie|imt\d?|cl|cp|cd|sts|usfm)\b')


def read_js(path):
    s = open(path, encoding='utf8').read()
    return json.loads(json.loads(s[s.index('=') + 1:].rstrip().rstrip(';')))


def clean(t):
    t = re.sub(r'\\(f|x|fe|fig|ef)\b.*?\\\1\*', '', t, flags=re.S)
    t = re.sub(r'\\(vp|va|ca|rq)\b.*?\\\1\*', '', t, flags=re.S)
    t = re.sub(r'\\\+?w\s+([^|\\]*)(\|[^\\]*)?\\\+?w\*', r'\1', t)
    t = re.sub(r'\\\+?(nd|sc)\s+(.*?)\\\+?\1\*', lambda m: m[2], t, flags=re.S)
    t = re.sub(r'\\\+?[a-z]+\d?\*', '', t)
    t = re.sub(r'\\\+?[a-z]+\d?\s?', '', t)
    t = t.replace('¶', '').replace('~', ' ')
    return re.sub(r'\s+([,.;:?!’”])', r'\1', re.sub(r'\s+', ' ', t)).strip()


def read_usfm(folder):
    """{book code: [[chapter, verse, text]]}; the title of a psalm is the verse 'title'. The letters that head the parts of
    Psalm 119, and words that stand before the first verse of a chapter, are joined to the verse that follows them."""
    out = {}
    for f in sorted(os.listdir(folder)):
        if not f.endswith('.usfm'): continue
        code = None; ch = 0; rows = []; cur = None; before = ''
        for line in open(os.path.join(folder, f), encoding='utf-8-sig'):
            line = line.rstrip('\n')
            m = re.match(r'\\id (\S+)', line)
            if m: code = m[1]; continue
            m = re.match(r'\\c (\d+)', line)
            if m: ch = int(m[1]); cur = None; continue
            if re.match(r'\\(qa|qc)\b|\\s\d? *\\tl\b', line) or ch == 119 and line.startswith('\\d '): before += ' ' + clean(line); cur = None; continue
            if SKIP.match(line): continue
            if re.match(r'\\d\b', line):
                cur = [ch, 'title', line]; rows.append(cur)
                # a verse number inside the title line belongs to the verse, not to the title
                if '\\v ' not in line: continue
                cur[2] = line.split('\\v ')[0]; line = '\\v ' + line.split('\\v ', 1)[1]
            parts = re.split(r'\\v (\S+)\s?', line)
            if parts[0].strip():
                if cur is not None: cur[2] += ' ' + parts[0]
                elif ch: before += ' ' + parts[0]
            for i in range(1, len(parts), 2):
                cur = [ch, parts[i], f'{before} {parts[i + 1]}']; rows.append(cur); before = ''
        if code: out.setdefault(code, []).extend([c, v, clean(t)] for c, v, t in rows if clean(t))
    return out


def titles(rows, ver, vm):
    """Where the Hebrew counts a psalm's title as part of verse 1, or the version prints the title in verse 1, so does the output."""
    out = []; hold = None
    for c, v, t in rows:
        if v == 'title':
            if f'Ps.{c}.1' in vm and vm[f'Ps.{c}.1'] == [f'{c}.title']: out.append([c, v, t])
            else: hold = t
            continue
        if hold and v == '1': t = hold + ' ' + t; hold = None
        if v == '1' and ver == 'ylt' and vm.get(f'Ps.{c}.1') == [f'{c}.title']: v = 'title+1'
        out.append([c, v, t])
    return out


def own_verses(asv, jps, site):
    """BUILD/data/v/own.json: where the site's own English column divides or lacks verses of its version.

    The column (American Standard New Testament, JPS Tanakh 1917) follows the verses of the Greek and Hebrew texts. This
    gives, for each site verse that differs, the version's own verses: [number, site verse, start, end] is a piece of the
    column's text, [number, text] is a verse that the column lacks, and an empty list means that the words stand elsewhere.
    No wording is changed.
    """
    T = {}
    def at(b, k, words, end=None):
        t = T.setdefault(b, read_js(f'{site}/text/{b}.js'))[k][1]
        s = t.index(words) if words else 0
        return [k, s, t.index(end) if end else len(t)]
    A = lambda code, c, vs: [[f'{c}.{v}', t] for x, v, t in asv[code] if x == c and v.isdigit() and int(v) in vs]
    whole = lambda b, n, k: [n, *at(b, k, None)]
    return {
        'John': {'7.52': [whole('John', '7.52', '7.52')] + A('JHN', 7, [53]), '8.12': A('JHN', 8, range(1, 12)) + [whole('John', '8.12', '8.12')]},
        'Acts': {'19.40': [['19.40', *at('Acts', '19.40', None, 'And when he had')], ['19.41', *at('Acts', '19.40', 'And when he had')]]},
        'Rom': {'16.24': A('ROM', 16, [25, 26, 27])},
        '2Cor': {'13.12': [['13.12', *at('2Cor', '13.12', None, 'All the saints')], ['13.13', *at('2Cor', '13.12', 'All the saints')]], '13.13': [whole('2Cor', '13.14', '13.13')]},
        '1John': {'2.13': [['2.13', *at('1John', '2.13', None)], ['2.13', *at('1John', '2.14', 'I have written unto you, little', 'I have written unto you, fathers')]],
                  '2.14': [['2.14', *at('1John', '2.14', 'I have written unto you, fathers')]],
                  '5.6': [['5.6', *at('1John', '5.6', None, 'And it is the Spirit')]], '5.7': [['5.7', *at('1John', '5.6', 'And it is the Spirit')]],
                  '5.8': [whole('1John', '5.8', '5.7'), whole('1John', '5.8', '5.8')]},
        '3John': {'1.14': [whole('3John', '1.14', '1.14'), whole('3John', '1.14', '1.15')], '1.15': []},
        'Rev': {'12.18': [], '13.1': [whole('Rev', '13.1', '12.18'), whole('Rev', '13.1', '13.1')]},
        'Neh': {'7.67': [whole('Neh', '7.67', '7.67')] + [[f'{c}.{v}', t] for c, v, t in jps['NEH'] if (c, v) == (7, '68')],
                **{f'7.{n}': [whole('Neh', f'7.{n + 1}', f'7.{n}')] for n in range(68, 73)}},
    }


def footnotes(src, build):
    """BUILD/data/v/notes.json: {version: {book: {site verse: [[number, footnote]]}}}, the footnotes that stand for a verse
    which the version leaves out of its text. The American Standard and World English versions print such a footnote at the
    verse's own number, the Berean at the verse before it ("... include 21 But this kind ..."). The wording is the version's."""
    out = {}
    for ver in ('bsb', 'web', 'asv'):
        folder = f'{src}/{VERSIONS[ver]}/usfm'
        books = read_usfm(folder)
        for f in sorted(os.listdir(folder)):
            if not f.endswith('.usfm'): continue
            s = open(os.path.join(folder, f), encoding='utf-8-sig').read(); code = re.match(r'\\id (\S+)', s)[1]
            b = next((b for b, c in NT.items() if c == code), None)
            if not b: continue
            kjv = json.load(open(f'{build}/data/v/kjv/{b}.json', encoding='utf8'))
            home = {n: k for k, x in kjv.items() if x for n in ([k] if isinstance(x, str) else [r[0] for r in x])}
            text = {f'{c}.{v}' for c, v, _ in books[code]}
            for part in re.split(r'\\c (?=\d)', s)[1:]:
                c = int(re.match(r'\d+', part)[0])
                for v, body in re.findall(r'\\v (\d+)\s(.*?)(?=\\v |\Z)', part, flags=re.S):
                    for note in re.findall(r'\\f \S+ (.*?)\\f\*', body, flags=re.S):
                        t = clean(re.sub(r'\\fr \S+\s*', '', note)); n = f'{c}.{v}'
                        if n in text:
                            n = f'{c}.{int(v) + 1}'
                            if n in text or n not in home or not re.search(rf'\binclude.*?\b{int(v) + 1} ', t): continue
                        out.setdefault(ver, {}).setdefault(b, {}).setdefault(home[n], []).append([n, t])
    return out


def main():
    src, site, build = sys.argv[1:4]
    vm = read_js(f'{site}/versemap_ot.js')
    greek = json.load(open(os.path.join(os.path.dirname(__file__), 'septuagint_verses.json'))); report = []
    for ver, folder in VERSIONS.items():
        books = read_usfm(f'{src}/{folder}/usfm')
        if ver == 'brenton':
            ez = books['EZR']; books['EZR'] = [r for r in ez if r[0] <= 10]; books['NEH'] = [[r[0] - 10, r[1], r[2]] for r in ez if r[0] > 10]
            books['EST'] = books['ESG']; books['DAN'] = books['DAG']
        os.makedirs(f'{build}/data/v/{ver}', exist_ok=True)
        for b, code in ONLY.get(ver, {**OT, **NT}).items():
            keys = list(read_js(f'{site}/text/{b}.js')); rows = books[code]
            if b == 'Ps': rows = titles(rows, ver, vm)
            ref = [f'{c}.{v}' for c, v, _ in rows]
            # the site's verse for each English verse
            back = {}
            for k in keys:
                for e in SPLIT.get(f'{b}.{k}') or vm.get(f'{b}.{k}', [k]): back.setdefault(e, []).append(k)
            std = {r: r for r in ref}
            if ver == 'brenton': std = {r: greek.get(b, {}).get(r, r) for r in ref}
            got = collections.defaultdict(list); prev = None; pend = []
            for i, (c, v, t) in enumerate(rows):
                ks = back.get(std.get(ref[i]))
                own = f'{c}.{v}'
                if v == 'title+1':
                    own = f'{c}.1'; ks = back[f'{c}.title'] + back[f'{c}.1']
                if not ks:
                    report.append((ver, b, own, 'only in this version', t[:70]))
                    nxt = next((back[std[r]][0] for r in ref[i + 1:] if std.get(r) in back), None)
                    # a verse without a counterpart stands with its own chapter
                    if prev is None or (nxt and prev.split('.')[0] != str(c) and nxt.split('.')[0] == str(c)): pend.append([own, t]); continue
                    got[prev].append([own, t]); continue
                k = ks[0]
                if pend: got[k].extend(pend); pend = []
                got[k].append([own, t]); prev = k
                for x in ks[1:]: got.setdefault(x, None)
            out = collections.OrderedDict()
            for k in keys:
                if k == '12.18' and b == 'Rev': out[k] = 0 if 'sand' in got['13.1'][0][1] else None; continue
                if k == '1.15' and b == '3John': out[k] = None; continue
                if k not in got: report.append((ver, b, k, 'not in this version', '')); continue
                g = got[k]
                out[k] = g if not g else g[0][1] if len(g) == 1 and g[0][0] == k else [[r.replace('.title', '.0'), t] for r, t in g]
            json.dump(out, open(f'{build}/data/v/{ver}/{b}.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(own_verses(read_usfm(f'{src}/eng-asv/usfm'), read_usfm(f'{src}/engjps/usfm'), site),
              open(f'{build}/data/v/own.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(footnotes(src, build), open(f'{build}/data/v/notes.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(report, open(f'{build}/versions-report.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print(collections.Counter((r[0], r[3]) for r in report))


if __name__ == '__main__': main()
