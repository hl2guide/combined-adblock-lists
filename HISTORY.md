# 2026-12-12
- Fixed some domains being plain (resulted in not blocking subdomains)

# 2026-11-07
- Changed commits to hourly run schedule

# 2026-11-07
- Started using cron-job.org instead for reliable scheduled commits

# 2026-11-06
- Updated GitHub Action to run off hour for more reliable schedule of runs

# 2026-11-01
- added more lists

# 2026-10-26
- upgraded to Python 3.15

# 2026-10-16
- added more blocklists

# 2026-10-04
- VITAL: sunset the cosmetic list after plenty of testing

1. The list was way too large and caused side effects
2. The blocklist and allowlist will remain

# 2026-10-01
- refactored code to allow for LINE modifications and cleaned up code

# 2026-09-25
- excluded filters for government tax websites for security reasons

# 2026-09-19
- excluded filters for popular banks for security reasons

# 2026-09-18
- removed regex filters from cosmetic list for performance reasons

# 2026-07-27
- Re-enabled "destroylist" lists (using CDN)

# 2026-07-19
- Disabled "destroylist" lists due to network errors

# 2026-07-03
- Changed to comply with GitHub file size limit (50MB)
- Added more lists

# 2026-05-28
- Added new list to blocklist
- Split blocklist to 80MB text files

# 2026-05-17

- Added more bad hosts to the blocklist
- Added government tracker blockers to the blocklist
- Added ShadowWhisperer blocklists

# 2026-05-05

- Fixed YouTube issues (monitoring)

# 2026-04-21

- Added some new lists
- Fixed a Byte Order Mark (BOM) problem caused by a few messier URLs

# 2026-02-27

- Added version string
- Testing increased number of workers in Python file

# 2026-02-25

- Added more languages : Dutch, Russian, Polish, Arabic etc.

# 2026-02-09

- Fixed unreliable URLs and found alternative
- Added major languages support : German, French, Korean etc

# Tested

Item | Improvement
---------|---------
`create_list_v2.py` execution time | from 25 seconds to about 2.5 seconds
total build and run time | from 30 seconds to about 19 seconds
frequency of generation (hours) | 3 changed to 6
GitHub Action | uses job caching to speed up runs
