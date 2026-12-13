"""Rebuild data/original_oddities.json for the Bugs & Oddities page from the restoration's faithfulness registers.

  python tools/sync-restoration-registers.py [--repo PATH_TO_darklands-restoration] [--previous data/original_oddities.json]

Reads docs/faithfulness/original_bugs.csv (the original bugs the game reproduces), docs/faithfulness/switches.csv (which rules
preset each fix is on in), docs/FIXED.md (the player's list of fixes) and docs/faithfulness/dormant.csv (the original's
hidden branches) of a checkout of github.com/Arkana-Mechanika-Studios/darklands-restoration, and records its
commit. The curated hidden branches, the reported leads and the earlier development's findings are carried over from the
previous data file (schema v1 or v2); tools/carried-over-verdicts.json records how each of them was re-checked against
the restoration (already in a register, confirmed and proposed for one, not a bug of 483.07, or still open), and the
script links the register entries and source lines it cites at the synced commit.
"""
import argparse
import collections
import csv
import datetime
import json
import os
import re
import subprocess

AREAS = {
    'cards': 'Cards and encounters',
    'rules': 'Rules',
    'battles': 'Battles',
    'events': 'Events',
    'screens/presentation': 'Screens',
    'travel': 'Travel',
    'host/audio': 'Sound',
    'persistence': 'Saved games',
}

VERDICTS = {
    'covered': 'In the registers',
    'confirmed-missing': 'Confirmed in the code, register entry proposed',
    'not-in-483.07': 'Not a bug of 483.07',
    'open': 'Still open',
}

REASONS = {
    'fixed-before-483.07': 'fixed before 483.07',
    'documentation': 'documentation',
    'platform': 'platform or host',
    'third-party-tool': 'third-party tool',
    'mechanic': 'intended rule',
    'code-refutes': 'the code does not do it',
    'retracted': 'retracted',
}


def without_flag_names(text: str) -> str:
    """A register note for the page: the names of the program's switches (FixSomething) are the register's, not a player's."""
    names = r'Fix[A-Z]\w+'
    text = re.sub(r'\s*\((?:fix flag )?' + names + r'(?:[;, ]+' + names + r')*\)', '', text)       # (FixSomething)
    text = re.sub(r'\(fix flag ' + names + r': ', '(', text)                                       # (fix flag FixSomething: why)
    text = re.sub(r'\s*Decision:.*$', '', text, flags=re.S)                                          # the register's own bookkeeping
    text = re.sub(r'[;,]? the switch of the rule is planned as ' + names, '', text)
    text = re.sub(r'^(?:OriginalBehaviour\.)?' + names + r'\s*[-:]\s*', '', text)                                            # a note that opens with the name
    text = re.sub(r'(?:OriginalBehaviour\.)?' + names, 'its fix', text)
    text = re.sub(r'\s*\(its fix[,;][^()]*\)', '', text)                                          # its register bookkeeping                             # whatever is left
    return text.strip()


ADDRESS = r'(?:R\d{3}\+0x[0-9A-Fa-f]+|DS:[0-9A-F]{4}|\+0x[0-9A-Fa-f]+)'


def without_addresses(text: str) -> str:
    """The original's addresses taken out of a title (they stay in the entry's details): a parenthesis that holds one, a leading
    code address (the sentence then starts at its verb), and "at <address>"."""
    text = re.sub(r'\s*\([^()]*' + ADDRESS + r'[^()]*\)', '', text)
    text = re.sub(r'^R\d{3}\+0x[0-9A-Fa-f]+(?:\.\.(?:0x)?[0-9A-Fa-f]+)?(?:\s*\([^()]*\))?\s*', '', text)
    text = re.sub(r'\s+at ' + ADDRESS + r'(?:\.\.(?:0x)?[0-9A-Fa-f]+)?', '', text)
    return text.strip()


def title_for(note: str) -> str:
    """The title of a bug: the register note's first clause without the switch names and the addresses; a clause that is only an
    address is left as the register wrote it (the address is then all it says)."""
    plain = without_flag_names(note)
    title = title_of(without_addresses(plain))
    title = title if (title[:1].isalnum() or title[:1] == '"') and len(title) >= 12 else title_of(plain)
    if title.count('(') > title.count(')'):  # a title cut inside a parenthesis ends before it
        title = title[:title.rindex('(')].rstrip(' ,;') + '...'
    return title


def title_of(note: str) -> str:
    """The first clause of a register note, as a short title."""
    first = re.split(r'(?<=[a-z0-9)])[.;:](\s|$)', note.strip(), maxsplit=1)[0].strip()
    first = re.sub(r'^\(-?\d+\)\s*', '', first)
    if len(first) > 110:
        first = first[:107].rsplit(' ', 1)[0] + '...'
    return first[:1].upper() + first[1:]


def without_research_links(text: str) -> str:
    """A carried-over text's markdown link to a research file of the code repository (not on the site) as plain words."""
    return re.sub(r'(are )?linked in \[[^\]]*\]\((?!https?:)[^)]*\.md\)', 'are in the project\'s research notes', text)


def plain_reason(decision: str) -> str:
    """A decision cell of the register as one plain sentence: the label, the dates and "the user's choice" taken off."""
    text = re.sub(r'^(keep|never|later|covered|fix):\s*(revisit later:\s*)?', '', decision.strip())
    text = re.sub(r"\s*\((the user's choice|F-1)[^()]*(\([^()]*\)[^()]*)*\)", '', text).strip()
    return text[:1].upper() + text[1:] if text else ''


def fixed_entries(path: str):
    """The entries of docs/FIXED.md as (register ids named, title, section heading, section anchor)."""
    section, anchor, found = '', '', []
    with open(path, encoding='utf-8') as f:
        text = f.read()
    for block in re.split(r'(?m)^(?=## |- \*\*|### )', text):
        if block.startswith('## '):
            section = block.splitlines()[0][3:].strip()
            # GitHub's anchor of a heading: lower case, punctuation dropped, spaces to hyphens.
            anchor = re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', section.lower()))
            continue
        m = re.match(r'(?:- \*\*(.+?)\*\*|### (.+))', block)
        if m and section:
            title = (m.group(1) or m.group(2)).strip().rstrip('.')
            found.append((set(re.findall(r'B-[0-9a-f]{6}', block)), title, section, anchor))
    return found


# Why a bug the game still reproduces in the Fixed rules is kept, read from the register's decision cell:
#   original   kept on purpose ("never", "keep", or a display setting off unless chosen): the 1992 behaviour stays;
#   planned    a fix is decided ("later", or a planned switch): planned_for names when, where the plan says it;
#   undecided  no decision recorded yet.
UNDECIDED_NOTE = 'Not decided yet: the remaining original bugs are reviewed during 1.3.'
BATTLE_FIXES = '1.3, with the battle fixes'


def kept_reason(row, kind, planned_switch):
    """The kept/planned_for fields of a kept row (see the comment above)."""
    if planned_switch or kind == 'later':
        # The battle fixes (the battle rows marked "later") were moved into 1.3 with the battle seam (plan decision 14,
        # 2026-12-10); the other "later" rows have no release named yet.
        return {'kept': 'planned', 'planned_for': BATTLE_FIXES if row['area'] == 'battles' else 'a later version'}
    if kind in ('never', 'keep', 'covered'):
        return {'kept': 'original'}
    return {'kept': 'undecided'}


def status_of(row, switches, entries, repo_url):
    """How the 1.2 rules treat one bug of the register: fixed in Fixed and Restored, fixed in every rule set, or kept.

    The switch rows name the bug ids they mend (their register column); a switch on in Original is a fix in every rule set,
    one on in Fixed only is a fix of the Fixed and Restored rules. A row without a switch is read from its decision cell.
    """
    mine = [s for s in switches if row['id'] in s['register'].split(';') and s['kind'] == 'flag']
    decision = row['decision'].strip()
    kind = decision.split(':', 1)[0] if decision else ''
    if mine and any('original' not in s['presets'] for s in mine):
        status, note = 'fixed', ''
    elif mine:
        status, note = 'every', ''
    elif kind == 'covered' and 'setting' in decision:
        # A display setting that is off unless the player turns it on does not make the bug fixed by default.
        status, note = 'kept', 'Fixed and Restored have a display setting, off unless chosen, that mends it.'
    elif kind in ('fix', 'covered'):
        status, note = 'fixed', ''
    else:
        status = 'kept'
        note = plain_reason(decision) if kind in ('keep', 'never') else ''
        if kind == 'later':
            note = 'An optional fixed rule is planned for a later version.'
    planned_switch = any('planned' == s['kind'] for s in switches if row['id'] in s['register'].split(';'))
    if planned_switch:
        status, note = 'kept', 'A fix is planned for a later version; Fixed does not have it yet.'
    result = {'status': status}
    if status == 'kept':
        result.update(kept_reason(row, kind, planned_switch))
        if not note and result['kept'] == 'undecided':
            note = UNDECIDED_NOTE
        if result.get('planned_for') == BATTLE_FIXES:
            note = 'A fix is planned for 1.3, with the battle fixes; Fixed does not have it yet.'
    if note:
        result['status_note'] = note
    if status != 'kept':
        for ids, title, section, anchor in entries:
            if row['id'] in ids:
                result['fixed_entry'] = {'title': title, 'section': section,
                                         'href': f'{repo_url}/blob/master/docs/FIXED.md#{anchor}'}
                break
    return result


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.environ.get('DARKLANDS_RESTORATION') or os.path.join(
        os.environ.get('DARKLANDS_ROOT') or os.path.dirname(here), 'code'))  # the project's code folder, beside website
    ap.add_argument('--previous', default=os.path.join(here, 'data', 'original_oddities.json'))
    ap.add_argument('--out', default=os.path.join(here, 'data', 'original_oddities.json'))
    ap.add_argument('--verdicts', default=os.path.join(here, 'tools', 'carried-over-verdicts.json'))
    args = ap.parse_args()

    registers = os.path.join(args.repo, 'docs', 'faithfulness')
    commit = subprocess.run(['git', '-C', args.repo, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    date = subprocess.run(['git', '-C', args.repo, 'log', '-1', '--format=%cs'], capture_output=True, text=True, check=True).stdout.strip()
    version = subprocess.run(['git', '-C', args.repo, 'describe', '--tags', '--abbrev=0'], capture_output=True, text=True).stdout.strip()
    if version:
        # A commit after the release tag is shown as the tag plus the number of commits since it (v0.9.0+1).
        since = subprocess.run(['git', '-C', args.repo, 'rev-list', '--count', f'{version}..HEAD'],
                               capture_output=True, text=True, check=True).stdout.strip()
        if since != '0':
            version += '+' + since

    with open(os.path.join(registers, 'original_bugs.csv'), encoding='utf-8') as f:
        bug_rows = list(csv.DictReader(f))
    with open(os.path.join(registers, 'dormant.csv'), encoding='utf-8') as f:
        dormant_rows = list(csv.DictReader(f))
    with open(os.path.join(registers, 'switches.csv'), encoding='utf-8') as f:
        switches = list(csv.DictReader(f))
    entries = fixed_entries(os.path.join(args.repo, 'docs', 'FIXED.md'))
    with open(args.previous, encoding='utf-8') as f:
        previous = json.load(f)

    repo_url = 'https://github.com/Arkana-Mechanika-Studios/darklands-restoration'
    reproduced = []
    for r in sorted(bug_rows, key=lambda r: (r['area'], r['type'], r['member'])):
        where = '.'.join(x for x in (r['type'], r['member']) if x)
        reproduced.append({
            'id': r['id'],
            'title': title_for(r['note']),
            'area': AREAS.get(r['area'], r['area']),
            'original': r['original'],
            'code': f"{r['file']}:{r['line']}" + (f" ({where})" if where else ''),
            'fix': '' if r['fix_flag'] in ('', 'none') else r['fix_flag'],
            'summary': without_flag_names(r['note']),
            **status_of(r, switches, entries, repo_url),
        })

    dormant_counts = [{'area': AREAS.get(a, a), 'count': n}
                      for a, n in collections.Counter(r['area'] for r in dormant_rows).most_common()]

    old = previous
    curated = old.get('dormant_curated') or old.get('dormant') or []
    earlier = old.get('earlier_findings') or old.get('known') or []
    reported = old.get('reported_groups') or []

    # The re-check of the carried-over entries against this version (tools/carried-over-verdicts.json).
    with open(args.verdicts, encoding='utf-8') as f:
        verdicts = json.load(f)['entries']
    register_lines = {}
    for name in ('original_bugs', 'dormant', 'divergences', 'uncertain', 'unreachable', 'exclusions'):
        path = os.path.join(registers, name + '.csv')
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                for n, line in enumerate(f, 1):
                    register_lines.setdefault(line.split(',', 1)[0], (name, n))
    reproduced_ids = {b['id'] for b in reproduced}

    def register_link(rid):
        if rid in reproduced_ids:
            return {'id': rid, 'href': '#' + rid}
        if rid not in register_lines:
            raise SystemExit(f'verdict cites {rid}, which is in no register of {version or commit[:7]}')
        name, n = register_lines[rid]
        return {'id': rid, 'href': f'{repo_url}/blob/{commit}/docs/faithfulness/{name}.csv#L{n}'}

    def source_link(code):
        path, _, line = code.partition(':')
        if not os.path.exists(os.path.join(args.repo, path)):
            raise SystemExit(f'verdict cites {path}, which is not in {version or commit[:7]}')
        return {'code': code, 'href': f'{repo_url}/blob/{commit}/{path}' + (f'#L{line}' if line else '')}

    def checked(entry, key):
        entry = {k: v for k, v in entry.items() if k != 'check'}
        if isinstance(entry.get('summary'), str):
            entry['summary'] = without_research_links(entry['summary'])
        v = verdicts.get(key)
        if v is None:
            raise SystemExit(f'no verdict for carried-over entry {key!r}')
        if v['verdict'] not in VERDICTS:
            raise SystemExit(f'{key}: unknown verdict {v["verdict"]!r}')
        label = VERDICTS[v['verdict']]
        if v['verdict'] == 'not-in-483.07':
            label += ' (' + REASONS[v['reason_kind']] + ')'
        elif v['verdict'] == 'covered' and not v.get('register'):
            label = 'Reproduced, noted in the code'
        entry['check'] = {
            'verdict': v['verdict'],
            'label': label,
            'register': [register_link(r) for r in v.get('register', [])],
            'source': [source_link(s) for s in v.get('source', [])],
            'original': v.get('original', ''),
            'note': v['note'],
        }
        return entry

    reported = [dict(g, entries=[checked(e, e['id'] or e['report']) for e in g.get('entries', [])]) for g in reported]
    earlier = [checked(e, e['id']) for e in earlier]
    known = {e['id'] or e['report'] for g in reported for e in g['entries']} | {e['id'] for e in earlier}
    stale = sorted(set(verdicts) - known)
    if stale:
        raise SystemExit(f'verdicts for entries that are no longer carried over: {stale}')
    verdict_counts = collections.Counter(e['check']['verdict'] for e in earlier + [e for g in reported for e in g['entries']])

    data = {
        'schema': 'darklands.original-oddities.public.v2',
        'source_repository': 'https://github.com/Arkana-Mechanika-Studios/darklands-restoration',
        'source_commit': commit,
        'source_commit_date': date,
        'source_version': version,
        'generated': datetime.date.today().isoformat(),
        'counts': {
            'reproduced': len(reproduced),
            'reproduced_with_fix': sum(1 for b in reproduced if b['fix']),
            'fixed': sum(1 for b in reproduced if b['status'] == 'fixed'),
            'fixed_every_mode': sum(1 for b in reproduced if b['status'] == 'every'),
            'kept': sum(1 for b in reproduced if b['status'] == 'kept'),
            'kept_original': sum(1 for b in reproduced if b.get('kept') == 'original'),
            'kept_planned': sum(1 for b in reproduced if b.get('kept') == 'planned'),
            'kept_undecided': sum(1 for b in reproduced if b.get('kept') == 'undecided'),
            'fixed_with_entry': sum(1 for b in reproduced if 'fixed_entry' in b),
            'fixed_player_changes': sum(1 for s in switches if s['kind'] == 'flag' and s['class'] == 'gameplay' and 'fixed' in s['presets']),
            'fixed_gameplay_rows': len({i for s in switches if s['kind'] == 'flag' and s['class'] == 'gameplay'
                                        and 'fixed' in s['presets'] for i in s['register'].split(';') if i}),
            'dormant_total': len(dormant_rows),
            'dormant_curated': len(curated),
            'reported_leads': sum(len(g.get('entries', [])) for g in reported),
            'earlier_findings': len(earlier),
            'carried_over': {k: verdict_counts.get(k, 0) for k in VERDICTS},
        },
        'checked_against': version or commit[:7],
        'reproduced': reproduced,
        'dormant_counts': dormant_counts,
        'dormant_curated': curated,
        'reported_groups': reported,
        'earlier_findings': earlier,
        'earlier_source': {k: old[k] for k in ('source_commit', 'source_commit_date') if k in old and old.get('schema', '').endswith('v1')}
                          or old.get('earlier_source', {}),
    }
    with open(args.out, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f"wrote {args.out}: {data['counts']} from {version or commit[:7]} ({date})")


if __name__ == '__main__':
    main()
