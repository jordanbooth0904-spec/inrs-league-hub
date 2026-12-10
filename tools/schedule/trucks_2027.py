"""Builds data/trucks-2027.json: the 2027 INRS Truck Series schedule.

Follows NASCAR's 2027 Craftsman Truck Series schedule (released Aug 26, 2026): 25 races, an 18-race regular
season and a 7-race Chase (rule book Rev 12.5.26). INRS Truck races are on the Tuesday of each NASCAR race week at
8 PM Eastern, as in 2026. Every race is 70% of the real distance (rule book), rounded half up the way the 2026
schedule was. Where the 2026 INRS Truck schedule ran the same track at a different length, or the real distance
isn't settled, the choice is noted beside the race and should be confirmed by the league. Stage lap = 33% of the
race (floor). Re-run after changing the list, then run tools/sync/season.py to rebuild seasons.json.
"""
import json, os, datetime
from zoneinfo import ZoneInfo

ET = ZoneInfo('America/New_York')
# (NASCAR race date, INRS track name, real laps, INRS laps override, name, note)
R = [
    ('2027-02-19', 'Daytona International Speedway Oval', 100, None, '', ''),
    ('2027-02-27', 'EchoPark Speedway (Atlanta) Oval', 135, None, '', ''),
    # Streets of St. Petersburg isn't on iRacing; 2026 INRS used Circuit Gilles Villeneuve (37 laps) for this slot.
    ('2027-03-06', 'Circuit Gilles Villeneuve', None, 37, '', 'Stands in for the Streets of St. Petersburg'),
    ('2027-04-02', 'Darlington Raceway', 147, None, '', ''),
    ('2027-04-09', 'Bristol Motor Speedway Single Pit Roads', 250, None, '', ''),
    ('2027-04-30', 'Texas Motor Speedway Oval', 167, None, '', ''),
    ('2027-05-08', 'Kansas Speedway Oval', 134, None, '', ''),
    ('2027-05-21', 'North Wilkesboro Speedway Oval', 250, None, '', ''),
    ('2027-05-28', 'Charlotte Motor Speedway Oval', 134, None, '', ''),
    ('2027-06-04', 'Nashville Superspeedway', 150, None, '', ''),
    ('2027-06-11', 'Pocono Raceway', 60, None, '', ''),
    ('2027-06-19', 'Michigan International Speedway', None, 90, '', ''),          # 2026 INRS length
    ('2027-07-10', 'Lime Rock Park Classic', None, 70, '', ''),                     # 2026 INRS length
    ('2027-07-17', 'EchoPark Speedway (Atlanta) Oval', 135, None, '', ''),
    ('2027-07-23', 'Lucas Oil Indianapolis Raceway Park Oval', 200, None, '', ''),
    ('2027-08-12', 'Bristol Motor Speedway Single Pit Roads', 250, None, '', ''),
    ('2027-08-20', 'Bowman Gray Stadium', 200, None, '', ''),
    ('2027-09-05', 'Canadian Tire Motorsport Park', 64, None, '', 'Regular-season finale'),
    ('2027-09-25', 'New Hampshire Motor Speedway Oval', 175, None, '', 'The iNRS Truck Series Chase begins'),
    ('2027-10-01', 'Kansas Speedway Oval', 134, None, '', ''),
    ('2027-10-15', 'Charlotte Motor Speedway Oval', 134, None, '', ''),
    ('2027-10-22', 'Phoenix Raceway Oval w/open dogleg', 150, None, '', ''),
    ('2027-10-29', 'Talladega Superspeedway', 94, None, '', ''),
    ('2027-11-05', 'Martinsville Speedway', 200, None, '', ''),
    ('2027-11-12', 'Homestead Miami Speedway Oval', 134, None, 'Championship', 'Season finale'),
]


def tuesday_of_week(day):
    d = datetime.date.fromisoformat(day)
    d -= datetime.timedelta(days=(d.weekday() - 1) % 7)  # back to that week's Tuesday
    return datetime.datetime(d.year, d.month, d.day, 20, 0, tzinfo=ET).isoformat()


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    t26 = json.load(open(os.path.join(root, 'data', 'trucks-2026.json')))
    races = []
    for i, (day, track, real, laps, name, note) in enumerate(R, 1):
        laps = laps or (real * 7 + 5) // 10  # 70%, halves round up (exact integer math)
        r = {'id': 'r%02d' % i, 'round': i, 'name': name, 'track': track, 'date': tuesday_of_week(day), 'dateOnly': True,
             'laps': laps, 'stageLap': int(laps * 0.33), 'srhId': None, 'recapUrl': '', 'status': 'scheduled', 'results': []}
        if note:
            r['note'] = note
        races.append(r)
    out = {'series': 'trucks', 'year': 2027, 'seasonId': None, 'updated': datetime.datetime.now(ET).isoformat(timespec='seconds'),
           'settings': {'name': 'INRS Truck Series', 'season': '2027', 'maxPerRace': 66, 'hubUrl': ''},
           'drivers': [dict(d) for d in t26['drivers']], 'races': races, 'penalties': [],
           'official': {'rows': [], 'teams': [], 'source': 'inrs'}}
    json.dump(out, open(os.path.join(root, 'data', 'trucks-2027.json'), 'w'), separators=(',', ':'))
    for r in races:
        print(r['round'], r['date'][:10], r['laps'], r['stageLap'], r['track'], r.get('note', ''))


if __name__ == '__main__':
    main()
