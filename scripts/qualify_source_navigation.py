"""Consumer checks for the two authorized complete source pages (no enhancer imports)."""

from collections import Counter
import argparse
import html
import json
from pathlib import Path
import re

from install_released_gnatdoc import digest, require
from qualify_released_gnatdoc import hashes, write

PIN = 'docs/source-native-bodies.json'
MODE = 'public-specifications-and-bodies'
PACKAGE = 'OpenCV.Image_Processing'
STEM = 'opencv-image_processing'
STAGED = {s: f'qualification-public/{STEM}.{s}' for s in ('ads', 'adb')}
PAGES = {s: f'api/source/{name}.html' for s, name in STAGED.items()}
CSS = 'api/gnatdoc-source.css'
CSS_SHA256 = '2e4eb69bd23e1ea97e3877383dc7e75d701429006c25581a0e16a75041823fdc'
CSS_LINK = '<link rel="stylesheet" href="gnatdoc-source.css">'
# Independently checked against the defining-token coordinates of GNAT's ALI
# file. Specification coordinates are derived by full native/source profile
# reconciliation. No rules for inferring new destinations from these numbers.
BODY_LINES = {3544: 6031, 4880: 7636, 4891: 7643, 4999: 7947, 6252: 10339, 6646: 10759}
OMISSION = 'unsupported-or-unresolved-profile'


def authorization(root, policy, native=None):
    """Check input-side evidence against independent source and pristine bytes."""
    require(policy == {'schema_version': 2, 'mode': MODE, 'native_manifest': PIN,
                       'native_manifest_sha256': policy.get('native_manifest_sha256')},
            'unapproved source-view policy')
    path = root / PIN
    raw = path.read_bytes()
    require(not path.is_symlink() and digest(raw) == policy['native_manifest_sha256'],
            'source/native authorization digest mismatch')
    pin = json.loads(raw)
    require(pin == {'schema_version': 2, 'mode': MODE, 'files': pin.get('files'),
                    'sources': {STAGED['ads']: input_identity(root, 'ads')},
                    'bodies': {STAGED['adb']: input_identity(root, 'adb')}},
            'source hash or package ownership differs from authorization')
    if native is not None:
        require(hashes(native) == pin['files'], 'pristine native files differ from authorization')
    return pin


def input_identity(root, suffix):
    path = root / 'src' / f'{STEM}.{suffix}'
    raw = path.read_bytes()
    header = r'^package ' + ('body ' if suffix == 'adb' else '') + re.escape(PACKAGE) + r' is$'
    require(not path.is_symlink() and len(re.findall(header, raw.decode('utf-8'), re.M)) == 1,
            'incorrect source package ownership: ' + path.name)
    return {'package': PACKAGE, 'sha256': digest(raw)}


def declarations(native_package, root):
    from link_gnatdoc_types import SECTION, Source

    source = Source(root / 'src')
    spec_line, body_line = (next(i for i, line in enumerate(
        (root / 'src' / f'{STEM}.{s}').read_text().splitlines(), 1)
        if line == f'package {"body " if s == "adb" else ""}{PACKAGE} is')
        for s in ('ads', 'adb'))
    entries = [{'anchor': None, 'kind': 'package', 'name': PACKAGE, 'line': spec_line,
                'body_source': STAGED['adb'], 'body_line': body_line}]
    profiles = {}
    for match in SECTION.finditer(native_package.read_text()):
        declaration = source.match(match[3])
        name, line = declaration['name'], declaration['start']
        profile = declaration['signature']
        kind = profile.split()[0]
        if kind not in {'procedure', 'function', 'type', 'subtype'}:
            kind = 'constant'
        entry = {'anchor': match[1], 'kind': kind, 'name': PACKAGE + '.' + name, 'line': line}
        if kind in {'procedure', 'function'}:
            if line in BODY_LINES:
                entry.update(body_source=STAGED['adb'], body_line=BODY_LINES[line])
            else:
                entry['body_omission'] = OMISSION
        profiles[match[1]] = profile
        entries.append(entry)
    require(len(entries) == 1 + len(source.top) and len(profiles) == len(source.top),
            'source navigation does not cover the native-backed public specification')
    require({entry['line'] for entry in entries if entry['anchor'] and 'body_line' in entry}
            == BODY_LINES.keys(), 'incomplete reviewed completion inventory')
    return sorted(entries, key=lambda row: row['line']), profiles


def link(href, text, *, native=False):
    attrs = ' class="view-source" target="_top"' if native else ''
    return f'<a{attrs} href="{href}">{text}</a>'


def package_projection(text, entries):
    """Remove just the reviewed insertions; all remaining bytes stay subject to the API oracle."""
    require(text.count(CSS_LINK) == 1, 'missing or duplicate native source stylesheet link')
    text = text.replace(CSS_LINK, '', 1)
    for row in entries:
        if row['anchor'] is None:
            marker = f'<h1>{PACKAGE}</h1>'
        else:
            headings = re.findall(r'<h4 id=' + row['anchor'] + r'>[^<]+</h4>', text)
            require(len(headings) == 1, 'missing or duplicate native source heading')
            marker = headings[0]
        insertions = link(PAGES['ads'].removeprefix('api/') + f"#L{row['line']}",
                          'View specification', native=True)
        if 'body_line' in row:
            insertions += ' ' + link(PAGES['adb'].removeprefix('api/') + f"#L{row['body_line']}",
                                     'View body', native=True)
        require(text.count(marker + insertions) == 1,
                'wrong native source destination: ' + row['name'] + f" at line {row['line']}")
        text = text.replace(marker + insertions, marker, 1)
    require('class="view-source"' not in text, 'fabricated or duplicate native source link')
    return text


def correspondence(entries, suffix):
    reverse = suffix == 'adb'
    here, there = ('body_line', 'line') if reverse else ('line', 'body_line')
    target = Path(PAGES['ads' if reverse else 'adb']).name
    label = 'View specification' if reverse else 'View body'
    pairs = sorted((row for row in entries if row['anchor'] and 'body_line' in row),
                   key=lambda row: row[here])
    package_link = link(f"{target}#L{entries[0][there]}", label)
    items = []
    for row in pairs:
        local, remote = row[here], row[there]
        items.append('<li>' + link(f'#L{local}', f"{row['name']} (line {local})") + ' — '
                     + link(f'{target}#L{remote}', f'{label} at line {remote}') + '</li>')
    return ('<nav aria-label="Ada source correspondence"><p>' + package_link + '</p>'
            '<details><summary>Corresponding operations</summary><ul>' + ''.join(items)
            + '</ul></details></nav>')


def check_source_page(path, root, suffix, entries):
    from highlight_gnatdoc_ada import highlight_text, strip_highlighting

    require(path.is_file(), 'missing authorized source page: ' + path.name)
    text = path.read_bytes().decode('utf-8')
    raw = (root / 'src' / f'{STEM}.{suffix}').read_bytes()
    name = STAGED[suffix]
    label = ('Complete implementation body, including private helpers.' if suffix == 'adb' else
             'Complete specification, including any private section.')
    head = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{name} — opencv_imgproc_ada</title><link rel="stylesheet" '
            'href="../../gnatdoc-source.css"></head><body class="source-view">'
            f'<h1>{name}</h1><p>{label} SHA-256: <samp>{digest(raw)}</samp></p>')
    require(text.startswith(head), 'source page ownership, digest or head mismatch')
    prefix = head + correspondence(entries, suffix) + '<pre class="source-code"><code>'
    end = '</code></pre></body></html>\n'
    require(text.startswith(prefix) and text.endswith(end), 'source correspondence or shell mismatch')
    code = text[len(prefix):-len(end)]
    line_marker = re.compile(r'<span class="source-line" id="L(\d+)">')
    parts = line_marker.split(code)
    lines = raw.decode('utf-8').splitlines(keepends=True)
    require(parts[0] == '' and parts[1::2] == [str(i) for i in range(1, len(lines) + 1)],
            'missing, duplicate or unordered source line anchors')
    for number, (markup, original) in enumerate(zip(parts[2::2], lines), 1):
        marker = f'<a class="source-line-number" href="#L{number}" aria-label="Line {number}"></a>'
        require(markup.startswith(marker) and markup.endswith('</span>'),
                f'wrong source line permalink at {name}:{number}')
        tokens = markup[len(marker):-len('</span>')]
        plain = strip_highlighting(tokens)
        require('<' not in plain and html.unescape(plain) == original,
                f'changed source text or unexpected markup at {name}:{number}')
        escaped = html.escape(original).replace('\r', '&#13;').replace('{', '&#123;').replace('}', '&#125;')
        expected = highlight_text(escaped)
        # A trailing Ada qualification tick (the aggregate opens on the next
        # line) is an operator in the released source lexer, unlike snippets.
        if re.search(r"\w'\n$", original) and expected.endswith('&#x27;\n'):
            expected = expected.removesuffix('&#x27;\n') + '<span class="ada-operator">&#x27;</span>\n'
        require(tokens == expected, f'corrupted syntax highlighting at {name}:{number}')
    return {'package': PACKAGE, 'source': name, 'page': PAGES[suffix], 'sha256': digest(raw),
            'lines': len(lines)}


def check(root, native, original, site, transformed, policy):
    authorization(root, policy, native)
    entries, profiles = declarations(original, root)
    projected = package_projection(transformed, entries)
    require((site / CSS).is_file() and digest((site / CSS).read_bytes()) == CSS_SHA256,
            'unapproved source stylesheet')
    spec, body = (check_source_page(site / PAGES[suffix], root, suffix, entries)
                  for suffix in ('ads', 'adb'))
    counts = Counter(e['body_omission'] for e in entries if 'body_omission' in e)
    linked = sum('body_line' in e for e in entries[1:])
    identity = {'schema_version': 2, 'mode': MODE, 'native_evidence': policy,
                'files': [{**spec, 'declarations': entries}],
                'bodies': [{**body, 'specification': PAGES['ads']}]}
    extra_counts = {'source_pages': 1, 'source_links': len(entries), 'body_pages': 1,
                    'body_operation_links': linked, 'body_operation_omissions': sum(counts.values())}
    report = {'package': entries[0], 'native_page': original.name, 'public_declarations': len(profiles),
              'specification_eligible': len(profiles), 'verified_specifications': len(entries) - 1,
              'public_callables': linked + sum(counts.values()), 'verified_operation_bodies': linked,
              'specification_percentage': round(100 * (len(entries) - 1) / len(profiles), 2),
              'body_percentage': round(100 * linked / (linked + sum(counts.values())), 2),
              'body_omissions': dict(counts), 'declarations': [
                  {**row, 'profile': profiles[row['anchor']], 'spec_source': STAGED['ads']}
                  for row in entries[1:]]}
    return projected, identity, extra_counts, report


def compiler_evidence(report, ali, root):
    """Check every public operation against GNAT 16.1 defining-token references.

    ALI references bind the defining token of the fully compiled overload to
    its completion, not a textual candidate selected by spelling or order.
    Compiler-only lines are diagnostic evidence, never added to the site.
    """
    from compare_gnatdoc_warnings import code_tokens, name_at
    from link_gnatdoc_types import Source

    spec = Source(root / 'src')
    body = (root / 'src' / (STEM + '.adb')).read_text().splitlines()
    text = ali.read_text()
    dep = re.findall(r'^X (\d+) ' + re.escape(STEM) + r'\.ad([sb])\n', text, re.M)
    require([suffix for _, suffix in dep] == ['s', 'b'], 'ambiguous GNAT ALI source ownership')
    spec_id, body_id = (number for number, _ in dep)
    spec_xrefs = text.split(f'\nX {spec_id} {STEM}.ads\n', 1)[1].split('\nX ', 1)[0]
    spec_xrefs = spec_xrefs.replace('\n. ', ' ')
    references = {}
    for match in re.finditer(r'^(\d+)[VU](\d+)\*(\w+)\b([^\n]*)', spec_xrefs, re.M):
        line, column = int(match[1]), int(match[2])
        # ALI omits the file id after the first reference in the same file.
        file_id, refs = spec_id, []
        for reference in re.finditer(r'(?:^| )(?:(\d+)\|)?(\d+)([A-Za-z=<>])(\d+)(?= |$)', match[4]):
            file_id = reference[1] or file_id
            if file_id == body_id and reference[3] == 'b':
                refs.append((reference[2], reference[4]))
        if refs:
            require(len(refs) == 1 and (line, column) not in references, 'ambiguous GNAT completion')
            references[line, column] = (match[3], *map(int, refs[0]))

    public = {d['start']: d for d in spec.top}
    expressions, omitted_expressions = [], []
    causes = Counter()
    for row in report['declarations']:
        if row['kind'] not in {'function', 'procedure'}:
            row['body_omission'] = 'not-a-callable'
            continue
        line = row['line']
        coordinate = line, public[line]['column']
        require(coordinate in references, 'missing GNAT completion: ' + row['name'])
        name, body_line, column = references[coordinate]
        require(row['name'].endswith('.' + name) and name_at(body[body_line - 1], column) == name and
                re.match(r'\s*' + row['kind'] + r'\s*$', body[body_line - 1][:column - 1]),
                'GNAT completion does not denote the expected defining token')
        header = ' '.join(code_tokens(s) for s in body[body_line - 1:body_line + 25])
        # A semicolon may separate formal parameters. Locate the top-level is,
        # not an expression inside a parameter default or a later declaration.
        depth = 0
        for match in re.finditer(r'\bis\b|[();]', header):
            if depth == 0 and match[0] in ('is', ';'):
                expression = match[0] == 'is' and header[match.end():].lstrip().startswith('(')
                break
            depth += (match[0] == '(') - (match[0] == ')')
        else:
            raise ValueError('missing GNAT completion header boundary: ' + name)
        row['gnat_completion'] = {'file': STAGED['adb'], 'line': body_line, 'column': column,
                                  'form': 'expression' if expression else 'ordinary'}
        if 'body_line' in row:
            require(row['body_line'] == body_line, 'reviewed body destination differs from GNAT completion')
            if expression:
                expressions.append(row['name'])
            continue

        profile = row['profile']
        # With only this child unit in the authority, the released lexical
        # resolver refuses external selected marks and unowned Standard names
        # when the ancestor is absent. Noninteger defaults are a separate limit.
        details = []
        if re.search(r'\bOpenCV\.[A-Za-z_]', profile):
            details.append('external-selected-mark')
        if re.search(r'\b(?:Natural|Positive|Boolean|Integer|Float|Long_Float|String)\b', profile):
            details.append('unowned-standard-mark-with-missing-parent')
        if any(not re.fullmatch(r'[0-9]+(?:_[0-9]+)*', default.strip())
               for default in re.findall(r':\s*=\s*([^;)]+)', profile)):
            details.append('noninteger-or-nonliteral-default')
        require(details, 'unexplained body omission: ' + row['name'])
        row['omission_details'] = details
        causes.update(details)
        if expression:
            omitted_expressions.append({'name': row['name'], 'specification_line': line,
                                        'compiler_body_line': body_line})

    report.update(expression_destinations=expressions, omitted_expression_completions=omitted_expressions,
                  overlapping_omission_causes=dict(causes), unexplained_omissions=0)


if __name__ == '__main__':
    from qualify_shared_production import ROOT

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ali', type=Path, required=True)
    parser.add_argument('--qualification', type=Path, required=True)
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    report = json.loads(args.qualification.read_text())['source_navigation']
    compiler_evidence(report, args.ali, ROOT)
    write(args.report, report)