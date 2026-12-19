"""Builds data/rules.json (the Rules tab) from the iNRS rule book.

Source: iNRS 2026 Season 6 Rule Book, Rev 12.5.26 (third release, rules/iNRS-Rule-Book-Rev12.5.26.pdf).
Sections follow the book's order and numbering. Wording is the book's, with spelling and grammar tidied.
Body format the site understands: blank line = new paragraph, "- " = bullet, "1. " = numbered item,
"| a | b |" rows = table (first row is the header), **bold**. When the rule book is revised, update the text
here, drop the new PDF in rules/, change REV/PDF, run this, and push.
"""
import json, os

REV = "Rev 12.5.26"
TITLE = "iNRS Season 6 Rule Book"
PDF = "rules/iNRS-Rule-Book-Rev12.5.26.pdf"
NOTE = "Disclaimer: the rule book is subject to change at any time, for any reason. If changes are made, the updated rule book will be posted and marked with a revision and date."

S = []
def sec(group, title, body):
    S.append({"group": group, "title": title, "body": body.strip("\n")})

L, R, C, CUP, TRK, AW, SUB = "League", "Race day rules and procedures", "Communication", "Cup Series", "Truck Series", "Season awards", "Substitute drivers"

sec(L, "League expectation statement", """
By participating in any iNRS sanctioned event you agree to adhere to the rules outlined in this document and follow league officials' decisions. Not only are you being held accountable for acting according to the rules in this rulebook, but you are also agreeing to adhere to the iRacing Sporting Code. Any interpretation or deviation of these rules will be dealt with by the admins at their discretion. **The admins' decisions are final.** Thank you all for keeping the league a safe and fun place to race and interact with other racers.
""")

sec(L, "League overview", """
iNRS is a sim racing league inside iRacing. We participate in the Cup and Truck series and run a full-length schedule, like the NASCAR series. We run the week prior to the real-life events. The schedule put out by NASCAR is where the events will be held each week, only adjusted when affected by a national holiday, server issues, or tracks that are not currently on the iRacing service.

Races are held 2 days a week: **Tuesday** (iNRS Truck Series) and **Thursday** (iNRS Cup Series).
""")

sec(L, "League membership options and dues", """
**1. Entries and charters, and what each includes**

| Tier | Entry | What it includes |
| Tier 1 · Hendrick | $100 | Guaranteed starting position, subject to attendance requirements; larger season payout share. |
| Tier 2 · Roush | $80 | Guaranteed starting position, subject to attendance requirements; smaller season payout share. |
| Tier 3 · Open | $65 | No guaranteed starting position. Season payout percentage depends on points and attendance. |
| Tier 4 · Crown Jewel Ringer | $50 | Limited starts, no guaranteed starting position, and no season payout eligibility. |

There will be 30 charters, shared between Tier 1 and Tier 2 and administered within one charter pool. Open entries must qualify when entries exceed the race-field limit.

The defending champion will receive a free entry into a Tier 4 charter, with the option to upgrade to the tier of their choice.

**2. Keeping your guaranteed starting position**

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
""")

sec(L, "General rules", """
1. It is up to league officials on any given race night to make the calls throughout a race. Series Coordinators and Admins reserve the right to black flag any driver that does not meet the organization's attitude or conduct expectations.
2. League officials reserve the right to make in-race judgement calls not specified in the league rules. Any objection with a decision is to be reviewed with the Series Coordinator and admins after the race via league direct message on Discord. Any attempt to argue, call out or speak negatively about a Series Coordinator or Admin will result in an infraction.
3. Series entry fees, when applicable, are due in advance of racing in the series. Payment details are in Discord. **Entry fees are non-refundable.**
""")

sec(R, "1. Practice procedures", """
- During any official iNRS practice session, driver conduct is expected to follow race day procedures.
- Any intentional wrecking or intentional disruption, as determined by race officials, will result in penalties or removal from the upcoming/next event.
""")

sec(R, "2. Drivers meeting", """
- Will occur during the 5-minute warm-up session. There shall not be any cars on track during this 5-minute session.
- Please listen, as it will contain vital information for the race along with reminders that will help your strategy planning and avoiding penalties.
- This information is not required to be repeated.
""")

sec(R, "3. Start of race and restart guidelines", """
- The leader has the option of lane choice and is the control car. The race starts on the iRacing green.
- The 2nd place driver at the start must maintain speed so as not to jump the start. All starts and restarts will be reviewed (black flag if found in violation of this rule).
- You are required to start where you qualify; no EOLs will be given.
- No lane change will be allowed until your car crosses the start/finish line on the initial start of the race and on all restarts. If caught, a black flag may be issued.
- The apron is out of bounds until after the start/finish line. If caught using it, a black flag will be given.
- The field must maintain pace car speed within +/- 3 MPH while pacing to the green.
- On the start, drivers must stay within one to one-and-a-half car lengths of the driver in front of them.
""")

sec(R, "4. Stage break", """
- Announced before the race and included in the drivers meeting.
- Pit road will close 2 laps before the stage break.
- The caution will be thrown at the conclusion of the stage lap, after the 10th place car has crossed the start/finish line (unless noted in the drivers meeting, e.g. road courses).
- If a caution comes out within 5 laps or less of the stage, the last completed green flag lap will become the scoring marker for the stage break.
- Stage scoring will be processed through the iRacing scoring system by lap.
""")

sec(R, "5. Cautions", """
- Cautions will be ON for all iNRS events. Road courses use local cautions only, except for the stage break.
- If iRacing does not put out a caution for an incident involving 2 or more drivers in the same incident, call it out to the race admin. The call-out over iRacing chat is "Caution, Caution, Caution!" If a driver calls for a caution and, after review, it is determined no caution was needed, that driver will be penalized with a black flag.
- Lucky dog and wave-arounds are managed by iRacing. No admin wave-arounds will be given.
- Drivers are required to catch the pace car and may not intentionally pass the pace car to attempt to gain an advantage. Violating this rule may result in a black flag.
""")

sec(R, "6. Final lap incident rule", """
- Last lap incidents will be reviewed after the race for any malicious intent.
- If a driver is found guilty of intentionally wrecking another driver on the final lap of a race, they will be given a penalty of last car on their respective lap, a pass-through penalty in the next race, and a 20-point penalty from their current points.
- While the driver who caused the incident is penalized, anyone caught up in the incident will not be given any advancement of positions, other than being scored ahead of the driver who caused it.
""")

sec(R, "7. Damaged car guidelines", """
- In the event of a loss of car power (out of fuel, blown engine, etc.) the driver is expected to tow back to the pits as soon as possible or request an EOL, so others don't receive a black flag. Failing to do so can bring an end-of-lead-lap penalty.
- If the car is under its own power but unable to maintain a reasonable caution pace, the driver must immediately request an EOL so other drivers catching up to the field aren't penalized. You may continue to pit road on the apron or off the racing surface. Failing to do so can bring an end-of-lead-lap penalty.
- No pushing of disabled cars is allowed. Failing to follow this can bring an end-of-lead-lap penalty.
""")

sec(R, "8. Pitting", """
- Drivers are not to drive through more than 3 pit stalls when entering or leaving their pit stall on pit road. If caught, a black flag may be given.
- When entering pit road, drivers are to remain single file in the outermost lane so all drivers can find their pit stall.
- Unsafe pit entry/exit will incur an iRacing black flag that will not be cleared by admins.
""")

sec(R, "9. Black flags and clearing", """
- Black flags will be issued by iRacing for in-race infractions.
- Series Coordinators and Admins will issue black flags per the rules.
- Black flags must be served under green flag conditions if issued under green. Failing to do so results in the default iRacing penalty, a DQ.
- If a driver receives a black flag in error, it must be called out immediately. A Series Coordinator or Admin will clear it.
- Pit road speeding penalties will be cleared and an EOL given while under caution, instead of the iRacing penalty. If you are caught speeding on pit road under green, iRacing will issue the penalty.
- Passing under yellow while under caution will be cleared and an EOL given.
- Any black flags that are cleared will be reviewed by the Series Coordinator and/or Admin.
- After review, if the flag was not a clearable offense, the driver will receive a 1-lap penalty assessed in scoring.
""")

sec(R, "10. Points calculator", """
- Points will be calculated following the real-life NASCAR system, including stage points and stage wins.
- Points will be updated in the days following the completion of the race week.
- Points will be shared through Discord, the points tab, the iNRS Hub and Sim Racer Hub.
""")

sec(R, "11. Stage racing", """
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
""")

sec(R, "12. Other race day procedures", """
- If a race has completed more than 50% of the scheduled distance and there is a server error, the results will be considered final, and the race will not be rescheduled or continued.
- If you elect to drive on the apron, you have to yield to traffic in the racing line when rejoining the track.
- At drafting tracks, no advancing your position below the yellow line. Failure to yield any gained positions within one lap will result in a black flag penalty.
- Excessive blinking/connection problems: a verbal warning for the 1st and 2nd infraction, parked in the pits for the 3rd infraction, and booted from the server on the 4th infraction.
- When the checkered flag has been taken, start to reduce speed. If you are not a top 3 finisher, report to pit road immediately after the race. If you are a top 3 finisher, continue back around the track and park your car at the start/finish line for a photo to be used for social media.
""")

sec(R, "13. Incident system", """
iNRS will track in-race incidents as they happen: cautions and last lap incidents only. If Race Control is not present at a race, the race will be reviewed later, before the next event.

There could be in-race penalties (black flag, EOL or DQ) assessed for:
- Aggressive driving with intent, causing a caution (RC discretion)
- Repeat offences by the same competitor, causing a caution (RC discretion)
- Excessive loss of car control causing a caution, and repeat self-spinners (RC discretion)

If the admins find a driver to be reckless and disrespectful toward another driver, warned or not, the admins reserve all rights to remove that driver from the race at that very moment, then review all incidents after the race to make a long-term decision on that driver's attendance in the league going forward.
""")

sec(R, "14. Claiming an incident", """
Drivers must claim responsibility during the caution directly following an incident. If an incident is not claimed during that caution, it goes to post-race review. A separate procedure will be announced for incidents without a following caution, including incidents at the finish.

| Incident claimed | Penalty |
| First | End of the longest line (EOL) |
| Second | EOL plus a one-lap hold |
| Third | Removal from the session, plus EOL at the start of the next race session |

Claiming an incident avoids an additional incident-specific post-race penalty, except in cases of egregious conduct. Claimed incidents can still count toward ongoing penalty standing and the purse-forfeiture threshold described below.

| Unclaimed at-fault incidents in one race | Post-race penalty |
| One | EOL for the next race |
| Two | EOL plus a drive-through at the start of the next race |
| Three | Race-purse forfeiture; suspension from the following week's race, plus a 10-point penalty |
""")

sec(R, "15. Race purse", """
If an unclaimed at-fault incident brings your race total to two or more at-fault incidents, you forfeit all purse money earned in that race. Both claimed and unclaimed at-fault incidents count toward that total, including your first claimed incident. Forfeited money goes to the next eligible driver in the payout order; substitutes and other ineligible drivers are skipped. This is separate from the applicable penalties for the unclaimed incident. A claimed incident alone does not trigger this forfeiture rule.

**False or overturned claims**

A false claim made to protect another driver is a separate disciplinary offense. If review overturns your claimed responsibility, the incident is removed from your at-fault record and related counts. Any in-race penalty already served stands and cannot be reversed or credited against future penalties.
""")

sec(R, "16. Penalty standing and clean racing", """
**Three qualifying incidents in two race appearances**

The review window is your two most recent races in which you participated in that series, not two calendar weeks. Three qualifying at-fault incidents within that window advance you one penalty-standing level.
- Your first claimed at-fault incident in each race does not count toward this threshold.
- Your second and later claimed at-fault incidents in that race do count.
- Every unclaimed incident found to be your fault counts.
- Racing incidents with no fault assigned to you do not count.

Incidents used for an escalation cannot be reused. Additional qualifying incidents count toward the next escalation within the same two-race window rules. Unused incidents do not remain eligible after falling outside that window.

| Standing | Sanction upon reaching that level |
| Level 0 | Clear standing |
| Level 1 | 10-point penalty |
| Level 2 | 25-point penalty |
| Level 3 | 40-point penalty |
| Level 4 | One-race ban |
| Level 5 | At least a three-race suspension, with the possibility of a league ban |
""")

sec(R, "17. Your first claimed EOL is your allowance", """
A race counts as clean if you participate and have no at-fault incidents, or only one at-fault incident that you claim on time and serve as the first-incident EOL. That one claimed incident does not make the race unclean. A second at-fault incident, or any unclaimed incident later found to be your fault, makes the race unclean. Racing incidents do not affect clean status. Intentional or malicious conduct is never protected by the allowance.
""")

sec(R, "18. Reducing your standing", """
Two consecutive clean race appearances reduce your standing by two levels. Each additional consecutive clean appearance reduces it by one more level, until Level 0. An unclean appearance breaks the streak. Missed races do not count as clean appearances or clear standing. Cup and Truck incident counts, penalty standings and clean-race streaks are separate.
""")

sec(R, "19. Incident reports", """
Reports will be posted within three business days of the race. For Thursday-night races, that means no later than Tuesday night. Reports will include the lap, responsible driver, offense, penalty if any, and the reasoning behind the decision.
""")

sec(R, "20. Protest system and appeals", """
Any driver may protest any other driver on their driving conduct during a race. The driving in question must cause damage to others, intentionally spin to bring out a caution, or break or abuse any other rule of the iNRS rule book. The nature of hard racing is that contact will occur. This rule is meant to curb overly malicious and dangerous driving.

All appeals must be submitted before practice for the next race in that series opens. Late appeals will not be accepted. A board of three non-driving members will handle decisions; member names and submission instructions will be announced separately.

**Procedure**
1. An incident occurs on track.
2. Administration reserves the right to enforce rules as they are seen on track.
3. The driver who was the victim, the aggressor, or a witness to the action protests the action in writing to the iNRS Admin Committee.
4. Protests will include a replay of the incident, with a short brief of how they believe it is malicious, or what rule is violated.
5. Administration will review and address individuals privately and post a notice on Discord of a completed protest. If anyone is penalized because of this, the penalty will be posted along with a report. All protests will be acknowledged within a 7-day period. Administration is encouraged to use progressive discipline unless the act is egregious enough to skip steps.

**Appeals**
1. A non-admin driver panel will be constructed from teams in the respective series. Teammates of involved drivers will not be selected. If this is not possible in that series, an alternative series may be selected to serve as a backup.
2. The driver panel will be given the appeal document, protest document, all evidence, and the penalty report. The panel will then be asked for their decision, and a vote of 75% or greater will be needed to overturn the administration's decision.
3. If the panel finds that the administration made an error or a penalty was too strict, the driver will have penalties lowered or removed. If the driver served their penalty before the appeal was filed and the penalty cannot be reversed, the driver will be moved down a tier on the penalty ladder.
4. The appeals panel has 14 days to return a decision to the administration. If the panel does not decide within 14 days, the administration's decision will stand.
5. After an incident has been viewed by the administration and a driver panel, it will not be appealable again.
""")

sec(C, "1. In-race communication", """
- All drivers are required to have a mic and must monitor the iRacing drivers' voice channel.
- There is a league Discord server. Drivers are encouraged to use this server for communication between teams and not flood the iRacing chat with strategy, so drivers can communicate race information (pit stops, spotting, and accidents). You are not required to use Discord in race, but are encouraged to, so the broadcast team can interview you.
- Arguing, directed profanity, harassment, or insulting any driver is not permitted. If you have a concern regarding another driver or an on-track incident, contact an admin after the race. Any driver found abusing this rule will be punished with a verbal warning to start; if that is not the end of it and harsh communications continue, admins can and will remove the guilty driver.
""")

sec(C, "2. Off-track communications", """
- Our private Discord will be the main source of communication between the league admins and drivers.
- All drivers are required to use their iRacing name and car number on the Discord server. This helps the league admin staff and broadcasters know who is who.
- Race detail changes will be communicated via Discord at least 24 hours before the drop of the green flag, if any changes are necessary.
- Any arguing, harassment, or insulting behavior in off-track communication areas will be subject to punishment; admins can and will remove the guilty driver.
""")

sec(CUP, "1. Race settings", """
- 30 charters (guaranteed starting spot, regardless of points)
- 50% of the laps of the real-life scheduled event
- 75% fuel capacity, except 100% at all superspeedway tracks
- Tires set to 6 per race (1 on the car to start the race, 5 in the pits)
- 8:00 PM ET: 50-minute practice to start each event
- 8:50 PM ET: 5-minute qualifying (10 minutes at road courses)
- 8:55 PM ET: 5-minute warm-up, driver announcements and meeting; admins set the lineup for the race based on a 43-driver field. Everyone without a charter must qualify for their spot (33-43)
- 9:00 PM ET: green flag
- 1 stage break
- Setups will be fixed by iRacing for the field
- Weather will be set to realistic for all events
""")

sec(CUP, "2. Qualifying procedures", """
- Qualifying is mandatory at all iNRS events.
- If a driver has an invalidated qualifying lap time, or has other technical issues while attempting, alert RC or the admin team immediately to avoid penalties or disqualification.
- Max field size will be limited to 43 cars. We will allow 50 cars into the iNRS server.
- In the event of more than 32 drivers, drivers without a charter will be required to qualify for those final starting spots (31-43).
""")

sec(CUP, "3. Cup Series Chase outline", """
At the end of the 26-race iNRS regular season, the top 16 drivers in points will have their point totals reset to the following amounts:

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

The final 10 races of the season will be the Chase, and the driver with the most points at the end of the season, after the reset, will be crowned champion.
""")

sec(CUP, "Team points and explanation", """
- Maximum of 4 drivers per team for scoring
- Minimum of 2 drivers per team for scoring

**Team points scoring**
- Each member will get points on finishing order (no stage points).
- Team points will be added up and then averaged, based on the top 2 finishing drivers.
- A team must have at least 2 drivers present in that week's race to calculate team points.
- The overall team champion will be crowned at the end of the 2026 season.
""")

sec(TRK, "1. Race settings", """
- 24 charters (guaranteed starting spot, regardless of points)
- 70% of the laps of the real-life scheduled events
- 75% fuel capacity, except 100% at all superspeedway tracks
- Tires set to 4 per race (1 on the truck to start the race, 3 in the pits)
- 8:00 PM ET: 50-minute practice to start each event
- 8:50 PM ET: 5-minute qualifying (10 minutes at road courses)
- 8:55 PM ET: 5-minute warm-up, driver announcements and meeting; admins set the lineup for the race based on a 40-driver field. Everyone outside the top 30 in points must qualify for their spot
- 9:00 PM ET: green flag
- 1 stage break
- Setups will be fixed by iRacing for the field
- Weather will be set to realistic for all events
""")

sec(TRK, "2. Qualifying procedures", """
- Qualifying is mandatory at all iNRS events.
- If a driver has an invalidated qualifying lap time, or has other technical issues while attempting, alert RC or the admin team immediately to avoid penalties or disqualification.
- Max field size will be limited to 36 trucks. We will allow 40 trucks into the iNRS server.
- In the event of more than 24 drivers, drivers without a charter will be required to qualify for those final starting spots (25-36).
""")

sec(TRK, "3. Truck Series Chase outline", """
At the end of the 18-race iNRS regular season, the top 10 drivers in points will have their point totals reset to the following amounts:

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

The final 7 races of the season will be the Chase, and the driver with the most points at the end of the season, after the reset, will be crowned champion.
""")

sec(AW, "Season awards (depending on the year's income and budget)", """
1. iNRS Cup and Truck Series regular season and overall champions will receive a custom-made iNRS trophy.
2. iNRS Cup and Truck team champions will receive a custom-made iNRS trophy. The iNRS Cup Series team champion will receive next season's entry fees free.
3. All-Star Race: cash payout to the winner.
4. Summer bracket tournament: cash payout to the bracket winner.
5. Each series will reward participation through the end of the season finale, for anyone who does not make the Chase. Points are virtually reset to zero (calculated separately from SimRacer Hub). The final 10 races will be scored for that driver by finishing position only (no stage points). After the championship race, the winner of this 10-race challenge will be awarded a $25 payout.
""")

sec(SUB, "Substitute drivers", """
- Substitutes may cover up to four regular-season races for an original driver.
- Points go to the original driver. The substitute receives no driver points of their own.
- A $20 registration fee applies for each different substitute used, not each race. These fees support individual race purses.
- Substitutes cannot collect individual race purses.
- Approved substitute appearances count toward charter attendance.
- A suspended driver cannot use a substitute to compete or earn points during the suspension.

The substitute receives disciplinary penalties for their own conduct, rather than those penalties transferring to the original driver. If a substitute retaliates on behalf of the original driver, the original driver may also be disciplined under the egregious-conduct rule.
""")

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
json.dump({"title": TITLE, "rev": REV, "pdf": PDF, "note": NOTE, "sections": S}, open(os.path.join(root, "data", "rules.json"), "w"), indent=1, ensure_ascii=False)
print(len(S), "sections")
