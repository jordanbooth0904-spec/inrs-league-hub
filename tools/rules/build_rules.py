"""Builds data/rules.json (the Rules tab) from the iNRS rule book.

Source: iNRS 2026 Season 6 Rule Book, Rev 12.5.26 (rules/iNRS-Rule-Book-Rev12.5.26.pdf).
Body format the site understands: blank line = new paragraph, "- " = bullet, "1. " = numbered item,
"| a | b |" rows = table (first row is the header), **bold**. When the rule book is revised, update the text
here (keep the wording), drop the new PDF in rules/, change REV/PDF, run this, and push.
"""
import json, os

REV = "Rev 12.5.26"
TITLE = "iNRS Season 6 Rule Book"
PDF = "rules/iNRS-Rule-Book-Rev12.5.26.pdf"

S = []
def sec(title, body, group=""):
    S.append({"title": title, "group": group, "body": body.strip("\n")})

sec("League expectation statement", """
By participating in any iNRS sanctioned event you agree to adhere to the rules outlined in this document and follow league officials' decisions. Not only are you being held accountable for acting according to the rules in this rulebook, but you are also agreeing to adhere to the iRacing Sporting Code. Any interpretation or deviation of these rules will be dealt with by the admins at their discretion. **The admins' decisions are final.** Thank you all for keeping the league a safe and fun place to race and interact with other racers.
""", "League")

sec("League overview", """
iNRS is a sim racing league inside iRacing. We participate in the Cup and Truck series and run a full-length schedule, like the NASCAR series. We run the week prior to the real-life events. The schedule put out by NASCAR is where the events will be held each week, only adjusted when affected by a national holiday, server issues, or tracks that are not currently on the iRacing service.

Races are held 2 days a week: **Tuesday** (iNRS Truck Series) and **Thursday** (iNRS Cup Series).
""", "League")

sec("Membership options and dues", """
**Entries and charters, and what each includes**

| Tier | Entry | What it includes |
| Tier 1 · Hendrick | $100 | Guaranteed starting position, subject to attendance requirements; larger season payout share. |
| Tier 2 · Roush | $80 | Guaranteed starting position, subject to attendance requirements; smaller season payout share. |
| Tier 3 · Open | $65 | No guaranteed starting position. Season payout percentage depends on points and attendance. |
| Tier 4 · Crown Jewel Ringer | $50 | Limited starts, no guaranteed starting position, and no season payout eligibility. |

There will be 30 charters: 20 Tier 1 and 10 Tier 2, administered within one charter pool. Open entries must qualify when entries exceed the race-field limit.

The defending champion will receive a free entry into a Tier 4 charter, with the option to upgrade to the tier of their choice.

**Keeping your guaranteed starting position**

Chartered entries must participate in at least six of the first ten races. An entry that does not meet that requirement becomes an open entry and loses its guaranteed starting position. Its payout percentage does not change. Participation in fewer than 65% of the season's races removes first priority for a charter the following season; it does not permanently remove eligibility. Approved substitutes count toward both attendance requirements.

Open entries have no minimum-start requirement, but attendance affects Tier 3 season payout percentages. Final field limits, payout details, and limited-start allowances will be announced separately.

Race purses will be paid one week after the race to allow for review and appeals. Money affected by an unresolved appeal will be held until the decision and then paid or reallocated. Sponsor-funded race prizes depend on confirmed funding and are not guaranteed every week.

**iNRS Cup Series (Thursday nights)**
- Must have an A/B class license at time of application
- Must have a minimum 1500 iRating at time of application
- Chase eligibility requirements

**iNRS Truck Series (Tuesday nights)**
- $30 entry fee
- No minimums required for this series
- Chase eligibility requirements
- Must declare at the beginning of the season if running for the championship (rules apply)
""", "League")

sec("General rules", """
1. It is up to league officials on any given race night to make the calls throughout a race. Series Coordinators and Admins reserve the right to black flag any driver that does not meet the organization's attitude or conduct expectations.
2. League officials reserve the right to make in-race judgement calls not specified in the league rules. Any objection with a decision is to be reviewed with the Series Coordinator and admins after the race via league direct message on Discord. Any attempt to argue, call out or speak negatively about a Series Coordinator or Admin will result in an infraction.
3. Series entry fees, when applicable, are due in advance of racing in the series. Payment details are in Discord. **Entry fees are non-refundable.**
""", "League")

sec("Practice, drivers meeting and starts", """
**Practice procedures**
- During any official iNRS practice session, driver conduct is expected to follow race day procedures.
- Any intentional wrecking or intentional disruption, as determined by race officials, will result in penalties or removal from the upcoming/next event.

**Drivers meeting**
- Will occur during the 5-minute warm-up session. There shall not be any cars on track during this 5-minute session.
- Please listen, as it will contain vital information for the race along with reminders that will help your strategy planning and avoiding penalties.
- This information is not required to be repeated.

**Start of race and restart guidelines**
- The leader has the option of lane choice and is the control car. The race starts on the iRacing green.
- The 2nd place driver at the start must maintain speed so as not to jump the start. All starts and restarts will be reviewed (black flag if found in violation of this rule).
- You are required to start where you qualify; no EOLs will be given.
- No lane change will be allowed until your car crosses the start/finish line on the initial start of the race. If caught, a black flag may be issued.
- The apron is out of bounds until after the start/finish line. If caught using it, a black flag will be given.
- The field must maintain pace car speed within +/- 3 MPH while pacing to the green.
- On the start, drivers must stay within one to one-and-a-half car lengths of the driver in front of them.
""", "Race day")

sec("Stage break", """
- Announced before the race and included in the drivers meeting.
- Pit road will close 2 laps before the stage break.
- The caution will be thrown at the conclusion of the stage lap, after the 10th place car has crossed the start/finish line (unless noted in the drivers meeting, e.g. road courses).
- If a caution comes out within 5 laps or less of the stage, the last completed green flag lap will become the scoring marker for the stage break.
- Stage scoring will be processed through the iRacing scoring system by lap.

**Stage racing**

The stage break lap will be predetermined before the event and follows the same structure as NASCAR:

| Stage position | Points |
| 1st | 10 |
| 2nd | 9 |
| 3rd | 8 |
| 4th | 7 |
| 5th | 6 |
| 6th | 5 |
| 7th | 4 |
| 8th | 3 |
| 9th | 2 |
| 10th | 1 |

The stage results will be determined by the running order at the end of the declared stage. A caution will be thrown for the stage after the leading car crosses the line.
""", "Race day")

sec("Cautions and the final lap", """
**Cautions**
- Cautions will be ON for all iNRS events. Road courses use local cautions only, except for the stage break.
- If iRacing does not put out a caution for an incident involving 2 or more drivers, call it out to the race admin. The call-out over iRacing chat is "Caution, Caution, Caution!" If a driver calls for a caution and, after review, it is determined no caution was needed, that driver will be penalized with a black flag.
- Lucky dog and wave-arounds are managed by iRacing. No admin wave-arounds will be given.
- Drivers are required to catch the pace car and may not intentionally pass the pace car to gain an advantage. Violating this rule may result in a black flag.

**Final lap incident rule**
- Last lap incidents will be reviewed after the race for any malicious intent.
- If a driver is found guilty of intentionally wrecking another driver on the final lap of a race, they will be given a penalty of last car on their respective lap, a pass-through penalty in the next race, and a 20-point penalty from their current points.
- While the driver who caused the incident is penalized, anyone caught up in the incident will not be given any advancement of positions, other than being scored ahead of the driver who caused it.
""", "Race day")

sec("Damaged cars and pitting", """
**Damaged car guidelines**
- In the event of a loss of car power (out of fuel, blown engine, etc.) the driver is expected to tow back to the pits as soon as possible or request an EOL, so others don't receive a black flag. Failing to do so can bring an end-of-lead-lap penalty.
- If the car is under its own power but unable to maintain a reasonable caution pace, the driver must immediately request an EOL so other drivers catching up to the field aren't penalized. You may continue to pit road on the apron or off the racing surface. Failing to do so can bring an end-of-lead-lap penalty.
- No pushing of disabled cars is allowed. Failing to follow this can bring an end-of-lead-lap penalty.

**Pitting**
- Drivers are not to drive through more than 3 pit stalls when entering or leaving their pit stall. If caught, a black flag may be given.
- When entering pit road, drivers are to stay single file in the outermost lane so all drivers can find their pit stall.
- Unsafe pit entry/exit will incur an iRacing black flag that will not be cleared by admins.
""", "Race day")

sec("Black flags", """
**Black flags**
- Black flags will be issued by iRacing for in-race infractions.
- Series Coordinators and Admins will issue black flags per the rules.
- Black flags must be served under green flag conditions if issued under green. Failing to do so results in the default iRacing penalty, a DQ.

**Black flag clearing**
- If a driver receives a black flag in error, it must be called out immediately. A Series Coordinator or Admin will clear it.
- Pit road speeding penalties under caution will be cleared and an EOL given instead of the iRacing penalty. If you are caught speeding on pit road under green, iRacing will issue the penalty.
- Passing under yellow while under caution will be cleared and an EOL given.
- Any black flags that are cleared will be reviewed by the Series Coordinator and/or Admin. After review, if the flag was not a clearable offense, the driver will receive a 1-lap penalty assessed in scoring.
""", "Race day")

sec("Points", """
- Points are calculated following the real-life NASCAR system, including stage points and stage wins.
- Points will be updated in the days following the completion of the race week.
- Points will be shared through Discord, the points tab, the iNRS Hub and Sim Racer Hub.
""", "Race day")

sec("Other race day procedures", """
- If a race has completed more than 50% of the scheduled distance and there is a server error, the results will be considered final, and the race will not be rescheduled or continued.
- If you elect to drive on the apron, you have to yield to traffic in the racing line when rejoining the track.
- At drafting tracks, no advancing your position below the yellow line. Failure to yield any gained positions within one lap will result in a black flag penalty.
- Excessive blinking/connection problems: a verbal warning for the 1st and 2nd infraction, parked in the pits for the 3rd, and booted from the server on the 4th.
- When the checkered flag has been taken, start to reduce speed. If you are not a top 3 finisher, report to pit road immediately after the race. If you are a top 3 finisher, continue back around the track and park at the start/finish line for a photo for social media.
""", "Race day")

sec("Incident system", """
iNRS tracks in-race incidents as they happen: cautions and last lap incidents only. If Race Control is not present at a race, the race will be reviewed later, before the next event.

There could be in-race penalties (black flag, EOL or DQ) for:
- Aggressive driving with intent, causing a caution (RC discretion)
- Repeat offences by the same competitor, causing a caution (RC discretion)
- Excessive loss of car control causing a caution, and repeat self-spinners (RC discretion)

If the admins find a driver to be reckless and disrespectful toward another driver, warned or not, the admins reserve all rights to remove that driver from the race at that moment, then review all incidents after the race to make a long-term decision on that driver's place in the league.

**Claiming an incident**

Drivers must claim responsibility during the caution directly following an incident. If an incident is not claimed during that caution, it goes to post-race review. A separate procedure will be announced for incidents without a following caution, including incidents at the finish.

| Incident claimed | Penalty |
| First | End of the longest line (EOL) |
| Second | EOL plus a one-lap hold |
| Third | Removal from the session, plus EOL at the start of the next race session |

Claiming an incident avoids an additional incident-specific post-race penalty, except in cases of egregious conduct. Claimed incidents can still count toward ongoing penalty standing and the purse-forfeiture threshold below.

| Unclaimed at-fault incidents in one race | Post-race penalty |
| One | EOL for the next race |
| Two | EOL plus a drive-through at the start of the next race |
| Three | Race-purse forfeiture; suspension from the following week's race, plus a 10-point penalty |
""", "Incidents and penalties")

sec("Race purse forfeiture and false claims", """
If an unclaimed at-fault incident brings your race total to two or more at-fault incidents, you forfeit all purse money earned in that race. Both claimed and unclaimed at-fault incidents count toward that total, including your first claimed incident. Forfeited money goes to the next eligible driver in the payout order; substitutes and other ineligible drivers are skipped. This is separate from the penalties for the unclaimed incident. A claimed incident alone does not trigger forfeiture.

**False or overturned claims**

A false claim made to protect another driver is a separate disciplinary offense. If review overturns your claimed responsibility, the incident is removed from your at-fault record and related counts. Any in-race penalty already served stands and cannot be reversed or credited against future penalties.
""", "Incidents and penalties")

sec("Penalty standing and clean racing", """
**Three qualifying incidents in two race appearances**

The review window is your two most recent races in which you participated in that series, not two calendar weeks. Three qualifying at-fault incidents within that window advance you one penalty-standing level.
- Your first claimed at-fault incident in each race does not count toward this threshold.
- Your second and later claimed at-fault incidents in that race do count.
- Every unclaimed incident found to be your fault counts.
- Racing incidents with no fault assigned to you do not count.

Incidents used for an escalation cannot be reused. Additional qualifying incidents count toward the next escalation under the same two-race window. Unused incidents stop counting once they fall outside the window.

| Standing | Sanction on reaching that level |
| Level 0 | Clear standing |
| Level 1 | 10-point penalty |
| Level 2 | 25-point penalty |
| Level 3 | 40-point penalty |
| Level 4 | One-race ban |
| Level 5 | At least a three-race suspension, with the possibility of a league ban |

**Your first claimed EOL is your allowance**

A race counts as clean if you participate and have no at-fault incidents, or only one at-fault incident that you claim on time and serve as the first-incident EOL. That one claimed incident does not make the race unclean. A second at-fault incident, or any unclaimed incident later found to be your fault, makes the race unclean. Racing incidents do not affect clean status. Intentional or malicious conduct is never protected by the allowance.

**Reducing your standing**

Two consecutive clean race appearances reduce your standing by two levels. Each additional consecutive clean appearance reduces it by one more level, until Level 0. An unclean appearance breaks the streak. Missed races do not count as clean appearances or clear standing. Cup and Truck incident counts, penalty standings and clean-race streaks are separate.

**Incident reports**

Reports will be posted within three business days of the race. For Thursday-night races, that means no later than Tuesday night. Reports include the lap, responsible driver, offense, penalty if any, and the reasoning behind the decision.
""", "Incidents and penalties")

sec("Protests and appeals", """
Any driver may protest any other driver's driving conduct during a race. The driving in question must cause damage to others, intentionally spin to bring out a caution, or break or abuse any other rule in this rule book. The nature of hard racing is that contact will occur; this rule is meant to curb overly malicious and dangerous driving.

All appeals must be submitted before practice for the next race in that series opens. Late appeals will not be accepted. A board of three non-driving members will handle decisions; member names and submission instructions will be announced separately.

**Procedure**
1. An incident occurs on track.
2. Administration reserves the right to enforce rules as they are seen on track.
3. The driver who was the victim, the aggressor, or a witness protests the action in writing to the iNRS Admin Committee.
4. Protests must include a replay of the incident, with a short brief of why they believe it was malicious or which rule was violated.
5. Administration will review and address individuals privately and post a notice on Discord of a completed protest. If anyone is penalized as a result, the penalty will be posted along with a report. All protests will be acknowledged within 7 days. Administration is encouraged to use progressive discipline unless the act is egregious enough to skip steps.

**Appeals**
1. A non-admin driver panel will be formed from teams in the respective series. Teammates of involved drivers will not be selected. If that isn't possible in the series, an alternative series may be used as a backup.
2. The driver panel will be given the appeal document, protest document, all evidence and the penalty report. A vote of 75% or more is needed to overturn the administration's decision.
3. If the panel finds the administration made an error or a penalty was too strict, the driver's penalties will be lowered or removed. If the driver served the penalty before the appeal was filed and it can't be reversed, the driver will be moved down a tier on the penalty ladder.
4. The appeals panel has 14 days to return a decision to the administration. If it doesn't decide within 14 days, the administration's decision stands.
5. After an incident has been viewed by the administration and a driver panel, it can't be appealed again.
""", "Incidents and penalties")

sec("Communication", """
**In-race communication**
- All drivers are required to have a mic and must monitor the iRacing drivers' voice channel.
- There is a league Discord server. Drivers are encouraged to use it for communication between teams rather than flooding iRacing chat with strategy, so drivers can communicate race information (pit stops, spotting and accidents). You are not required to use Discord in race, but are encouraged to, so the broadcast team can interview you.
- Arguing, directed profanity, harassment, or insulting any driver is not permitted. If you have a concern about another driver or an on-track incident, contact an admin after the race. A driver abusing this rule gets a verbal warning to start; if harsh communication continues, admins can and will remove the driver.

**Off-track communication**
- Our private Discord is the main source of communication between league admins and drivers.
- All drivers are required to use their iRacing name and car number on the Discord server. This helps league admin staff and broadcasters know who is who.
- Race detail changes will be communicated via Discord at least 24 hours before the green flag, if any changes are necessary.
- Any arguing, harassment or insulting behavior in off-track communication areas will be subject to punishment; admins can and will remove the driver.
""", "League")

sec("Cup Series: race settings and qualifying", """
**Race settings**
- 30 charters (guaranteed starting spot, regardless of points)
- 50% of the laps of the real-life scheduled event
- 75% fuel capacity, except 100% at all superspeedway tracks
- Tires set to 6 per race (1 on the car to start, 5 in the pits)
- 8:00 PM ET: 50-minute practice to start each event
- 8:50 PM ET: 5-minute qualifying (10 minutes at road courses)
- 8:55 PM ET: 5-minute warm-up, driver announcements, drivers meeting, and admins set the lineup. 43-driver field; everyone without a charter must qualify for their spot (33-43)
- 9:00 PM ET: green flag
- 1 stage break
- Setups fixed by iRacing for the field
- Weather set to realistic for all events

**Qualifying procedures**
- Qualifying is mandatory at all iNRS events.
- If a driver has an invalidated qualifying lap or other technical issues while attempting, alert RC or the admin team immediately to avoid penalties or disqualification.
- Max field size is 43 cars. 50 cars are allowed into the iNRS server.
- With more than 32 drivers, drivers without a charter must qualify for the final starting spots (31-43).
""", "Cup Series")

sec("Cup Series: the Chase", """
At the end of the 26-race iNRS regular season, the top 16 drivers in points have their point totals reset to:

| Place | Points |
| 1st | 2100 |
| 2nd | 2075 |
| 3rd | 2065 |
| 4th | 2060 |
| 5th | 2055 |
| 6th | 2050 |
| 7th | 2045 |
| 8th | 2040 |
| 9th | 2035 |
| 10th | 2030 |
| 11th | 2025 |
| 12th | 2020 |
| 13th | 2015 |
| 14th | 2010 |
| 15th | 2005 |
| 16th | 2000 |

The final 10 races of the season are the Chase, and the driver with the most points at the end of the season, after the reset, is crowned champion.
""", "Cup Series")

sec("Cup Series: team points", """
- Maximum of 4 drivers per team for scoring
- Minimum of 2 drivers per team for scoring

**Team points scoring**
- Each member gets points on finishing order (no stage points).
- Team points are added up and then averaged, based on the top 2 finishing drivers.
- A team must have at least 2 drivers present in that week's race to score team points.
- The overall team champion is crowned at the end of the season.
""", "Cup Series")

sec("Truck Series: race settings and qualifying", """
**Race settings**
- 24 charters (guaranteed starting spot, regardless of points)
- 70% of the laps of the real-life scheduled events
- 75% fuel capacity, except 100% at all superspeedway tracks
- Tires set to 4 per race (1 on the truck to start, 3 in the pits)
- 8:00 PM ET: 50-minute practice to start each event
- 8:50 PM ET: 5-minute qualifying (10 minutes at road courses)
- 8:55 PM ET: 5-minute warm-up, driver announcements, drivers meeting, and admins set the lineup. 40-driver field; everyone outside the top 30 in points must qualify for their spot
- 9:00 PM ET: green flag
- 1 stage break
- Setups fixed by iRacing for the field
- Weather set to realistic for all events

**Qualifying procedures**
- Qualifying is mandatory at all iNRS events.
- If a driver has an invalidated qualifying lap or other technical issues while attempting, alert RC or the admin team immediately to avoid penalties or disqualification.
- Max field size is 36 trucks. 40 trucks are allowed into the iNRS server.
- With more than 24 drivers, drivers without a charter must qualify for the final starting spots (25-36).
""", "Truck Series")

sec("Truck Series: the Chase", """
At the end of the 18-race iNRS regular season, the top 10 drivers in points have their point totals reset to:

| Place | Points |
| 1st | 2100 |
| 2nd | 2075 |
| 3rd | 2065 |
| 4th | 2060 |
| 5th | 2055 |
| 6th | 2050 |
| 7th | 2045 |
| 8th | 2040 |
| 9th | 2035 |
| 10th | 2030 |

The final 7 races of the season are the Chase, and the driver with the most points at the end of the season, after the reset, is crowned champion.
""", "Truck Series")

sec("Season awards", """
Depending on the year's income and budget:
1. iNRS Cup and Truck Series regular season and overall champions receive a custom-made iNRS trophy.
2. iNRS Cup and Truck team champions receive a custom-made iNRS trophy. The iNRS Cup Series team champion also receives next season's entry fees free.
3. All-Star Race: cash payout to the winner.
4. Summer bracket tournament: cash payout to the bracket winner.
5. Each series rewards participation through the season finale for anyone who does not make the Chase: points are virtually reset to zero (calculated separately from SimRacer Hub), and the final 10 races are scored by finishing position only (no stage points). After the championship race, the winner of this 10-race challenge is awarded a $25 payout.
""", "League")

sec("Substitute drivers", """
- Substitutes may cover up to four regular-season races for an original driver.
- Points go to the original driver. The substitute receives no driver points of their own.
- A $20 registration fee applies for each different substitute used, not each race. These fees support individual race purses.
- Substitutes cannot collect individual race purses.
- Approved substitute appearances count toward charter attendance.
- A suspended driver cannot use a substitute to compete or earn points during the suspension.

The substitute receives disciplinary penalties for their own conduct, rather than those penalties transferring to the original driver. If a substitute retaliates on behalf of the original driver, the original driver may also be disciplined under the egregious-conduct rule.
""", "League")

NOTE = "The rule book is subject to change at any time, for any reason. If changes are made, the updated rule book will be posted and marked with a revision and date."

ORDER = ["League", "Race day", "Incidents and penalties", "Cup Series", "Truck Series"]
S.sort(key=lambda x: ORDER.index(x["group"]))
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
json.dump({"title": TITLE, "rev": REV, "pdf": PDF, "note": NOTE, "sections": S}, open(os.path.join(root, "data", "rules.json"), "w"), indent=1, ensure_ascii=False)
print(len(S), "sections")
