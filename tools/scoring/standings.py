#!/usr/bin/env python3
"""Build a season's standings table (data['official']['rows']) from its race results, using points.py.

  python3 tools/scoring/standings.py data.json cup [--write] [--drop N] [--check]

Rows carry the same fields the site already reads from SimRacerHub. --check compares against the rows currently in
the file (drivers outside the Chase reset). --write replaces them. From 2027 the Chase reset is applied (rules.json "chase").
Penalties: race penalties are already in each result's 'pen'; season-level penalties come from data['seasonPenalties']
({driverId: points <= 0}). Teams are left to the manual team standings.
"""
import json, sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import points

def is_points_race(r):
    return 'duel' not in (r.get('name') or '').lower() and not r.get('nonPoints') and not r.get('exhibition')


def chase_plan(D, series):
    """Regular-season finale and Chase start from the schedule: the Nth and (N+1)th points races (Duels and
    non-points races don't count toward N)."""
    C = points.RULES[series].get('chase')
    if not C:
        return None
    pr = [r for r in sorted(D['races'], key=lambda r: r['round']) if is_points_race(r)]
    if len(pr) <= C['regular']:
        return None
    return {'size': len(C['reset']), 'reset': C['reset'], 'finale': pr[C['regular'] - 1]['round'], 'start': pr[C['regular']]['round'],
            'declaredOnly': C.get('declaredOnly')}


def build(D, series, drop=None):
    """Season standings. With a Chase in the rules (2027 on): through the regular-season finale it's the normal table
    with the cut line marked; once the finale is scored, the top drivers are reset (seed order) and only add Chase-race
    points, and they rank ahead of everyone else. Returns (rows, afterRound, chase info or None)."""
    plan = None if drop else chase_plan(D, series)  # re-scoring 2026 (drop rule) never models the Chase
    rows, after = _build(D, series, drop)
    if not plan:
        return rows, after, None
    info = {'line': plan['size'], 'finale': plan['finale'], 'start': plan['start'], 'reset': False}
    fin = next((r for r in D['races'] if r['round'] == plan['finale']), None)
    if not fin or fin['status'] != 'complete' or not fin.get('results'):
        return rows, after, info
    reg, _ = _build(D, series, drop, upto=plan['finale'])
    decl = {d['id'] for d in D['drivers'] if d.get('champ')}
    elig = [o for o in reg if not plan['declaredOnly'] or not decl or o['driverId'] in decl]
    seeds = {o['driverId']: i for i, o in enumerate(elig[:plan['size']])}
    chase_pts = {}
    for r in D['races']:
        if r['round'] > plan['finale'] and r['status'] == 'complete' and r.get('results') and is_points_race(r):
            for x in r['results']:
                chase_pts[x['driverId']] = chase_pts.get(x['driverId'], 0) + (x.get('pts') or 0)
    for o in rows:
        if o['driverId'] in seeds:
            o['seed'] = seeds[o['driverId']] + 1
            o['regPts'] = next(q['pts'] for q in reg if q['driverId'] == o['driverId'])
            o['pts'] = plan['reset'][seeds[o['driverId']]] + chase_pts.get(o['driverId'], 0)
    rows.sort(key=lambda o: (0 if 'seed' in o else 1, -o['pts'], -o['wins'], -o['t5']))
    for i, o in enumerate(rows):
        o['pos'] = i + 1; o['behLead'] = rows[0]['pts'] - o['pts']; o['behNext'] = (rows[i - 1]['pts'] - o['pts']) if i else 0
    info['reset'] = True
    return rows, after, info


def _build(D, series, drop=None, upto=None):
    races = [r for r in sorted(D['races'], key=lambda r: r['round']) if r['status'] == 'complete' and r.get('results') and (upto is None or r['round'] <= upto)]
    scored = []
    for r in races:
        duel = 'duel' in (r.get('name') or '').lower()
        P = {x['driverId']: {'finish': 0, 'stage': x.get('stage') or 0, 'bonus': x.get('bonus') or 0, 'pen': x.get('pen') or 0,
                             'total': x.get('pts') or 0, 'fin': x['fin']} for x in r['results']}
        scored.append({'kind': 'duel' if duel else 'race', 'nonPoints': bool(r.get('nonPoints')) or all(not (x.get('pts') or 0) for x in r['results']), 'points': P})
    S = {t['driverId']: t for t in points.standings(series, scored, D.get('seasonPenalties'), drop=drop)}
    team = {d['id']: d.get('team', '') for d in D['drivers']}
    rows = []
    for did, t in S.items():
        R = [x for r, sc in zip(races, scored) if sc['kind'] != 'duel' and not sc['nonPoints'] for x in r['results'] if x['driverId'] == did]  # stats skip Duels and non-points races
        n = len(R)
        rows.append({'driverId': did, 'pts': t['pts'], 'starts': n, 'counted': t['counted'], 'wins': sum(x['fin'] == 1 for x in R),
                     'led': sum(x.get('lapsLed') or 0 for x in R), 't5': sum(x['fin'] <= 5 for x in R), 't10': sum(x['fin'] <= 10 for x in R),
                     'podiums': sum(x['fin'] <= 3 for x in R), 'poles': sum((x.get('start') or 0) == 1 for x in R),
                     'stgWins': sum((x.get('stage') or 0) == points.RULES[series]['stage'][0] for x in R), 'stgPts': t['stagePts'],
                     'bnsPts': t['bonusPts'], 'penPts': t['penPts'], 'laps': sum(x.get('lapsComp') or 0 for x in R),
                     'inc': sum(x.get('inc') or 0 for x in R), 'incPerRace': round(sum(x.get('inc') or 0 for x in R) / n, 2) if n else 0,
                     'rating': None, 'team': team.get(did, '')})
    rows.sort(key=lambda o: (-o['pts'], -o['wins'], -o['t5']))
    for i, o in enumerate(rows):
        o['pos'] = i + 1; o['behLead'] = rows[0]['pts'] - o['pts']; o['behNext'] = (rows[i - 1]['pts'] - o['pts']) if i else 0
    return rows, max([r['round'] for r in races] or [0])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('series')
    ap.add_argument('--write', action='store_true'); ap.add_argument('--check', action='store_true'); ap.add_argument('--drop', type=int)
    a = ap.parse_args(); D = json.load(open(a.data))
    rows, after, chase = build(D, a.series, a.drop)
    if a.check:
        cut = D['official'].get('chaseCutoff') or 0
        old = {o['driverId']: o for o in D['official']['rows'] if o['pos'] > cut}
        keys = ['pts', 'starts', 'counted', 'wins', 'led', 't5', 't10', 'podiums', 'poles', 'stgWins', 'stgPts', 'bnsPts', 'penPts', 'laps', 'inc']
        diff = [(o['driverId'], k, o[k], old[o['driverId']].get(k)) for o in rows if o['driverId'] in old for k in keys if old[o['driverId']].get(k) is not None and o[k] != old[o['driverId']].get(k)]
        print('checked %d drivers x %d fields: %d differences' % (len(old), len(keys), len(diff)))
        for x in diff[:20]: print('  ', x)
    if a.write:
        D['official']['rows'] = rows; D['official']['afterRound'] = after; D['official']['source'] = 'INRS points engine'
        D['official'].pop('chaseCutoff', None); D['official'].pop('chaseLine', None)
        if chase:  # chaseLine: the cut line during the regular season; chaseCutoff: set once the reset is applied
            D['official']['chaseLine'] = chase['line']; D['official']['chaseFinale'] = chase['finale']
            if chase['reset']: D['official']['chaseCutoff'] = chase['line']
        json.dump(D, open(a.data, 'w'), separators=(',', ':')); print('standings written:', len(rows), 'drivers')
