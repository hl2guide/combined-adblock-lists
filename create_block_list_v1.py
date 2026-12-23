
"""
Creates a combined text file of blocklist filters every hour using GitHub actions.
"""

# Downloads in parallel and then combines cosmetic filter lists into one text file.
# It also REMOVES allow rules, comment lines and duplicate lines.

# Version 1.0.17
# Edited: 2026-12-12 18:28:54 +11:00

# Generated using AI (duck.ai)
# Tested on local PC and on GitHub

# IMPORTS
from datetime import datetime
from zoneinfo import ZoneInfo
import queue
import threading
import time
import urllib.request
import sys
import validators
# import whois

start = time.perf_counter()

# def is_registered(domain: str) -> bool:
#     domain = domain.removeprefix("||")
#     domain = domain.removesuffix("^")
#     try:
#         w = whois.whois(domain)
#         return bool(w.domain_name)
#     except Exception:
#         return False

def is_domain(domain: str) -> bool:
    """ Returns a boolean for if a domain is in a valid format. """
    domain = domain.removeprefix("||")
    domain = domain.removesuffix("^")
    return validators.domain(domain) is True

def datetime_sydney() -> str:
    """
    Returns the current datetime in Sydney, Australia as a string.

    Returns:
        string: The current datetime in Sydney, Australia.
    """
    now = datetime.now(ZoneInfo("Australia/Sydney"))
    return now.strftime("%Y.%m.%d.%H%M%z AEST")  # e.g., 2025.11.22.1435+1100

def download_worker(url_q: queue.Queue, result_q: queue.Queue):
    """
    Pull a URL from `url_q`, fetch its text, and push the result onto `result_q`.
    Any exception is caught and reported, then the thread moves on to the next URL.
    """
    while True:
        try:
            url = url_q.get_nowait()
        except queue.Empty:
            break  # nothing left for this thread

        try:
            # Fetch the raw bytes; we’ll decode as UTF‑8 (fallback to latin‑1)
            with urllib.request.urlopen(url, timeout=60) as resp:
                raw = resp.read()
                try:
                    txt = raw.decode("utf-8")
                except UnicodeDecodeError:
                    txt = raw.decode("latin-1")   # best‑effort fallback

            # Push the successful result (url, text) onto the result queue
            result_q.put((url, txt))
            print(f"\n[{threading.current_thread().name}] ✓ {url}")

        except (TimeoutError, ConnectionRefusedError, ConnectionResetError, BrokenPipeError, OSError) as exc:
            # Record the failure so the main thread can see it
            result_q.put((url, f"<error: {exc}>"))
            print(f"[{threading.current_thread().name}] ✗ {url} - {exc}")

        finally:
            url_q.task_done()

def main():
    """
    The main function.
    """

    # Queues: one for work, one for results
    work_q = queue.Queue()
    result_q = queue.Queue()

    for u in TESTING_URLS:
        work_q.put(u)

    # Start the worker threads
    threads = []
    for i in range(NUM_WORKERS):
        t = threading.Thread(
            target=download_worker,
            args=(work_q, result_q),
            name=f"Worker-{i+1}"
        )
        t.start()
        threads.append(t)

    # Wait until all URLs have been processed
    work_q.join()

    # All workers are now idle; optionally join them cleanly
    for t in threads:
        t.join()

    # -----------------------------------------------------------------
    # Assemble the final string that holds every successful download.
    # You could also keep a dict if you need per‑URL access.
    # -----------------------------------------------------------------
    all_text1 = ""
    errors = []

    while not result_q.empty():
        url, payload = result_q.get()
        if payload.startswith("<error"):
            errors.append((url, payload))
        else:
            # Separate each file with a clear delimiter (optional)
            all_text1 += f"\n--- Begin {url} ---\n{payload}\n--- End {url} ---\n"

    # -----------------------------------------------------------------
    # Output / further processing
    # -----------------------------------------------------------------
    #print("\n=== Combined Text ===")
    #print(ALL_TEXT[:500])          # preview first 500 chars
    #print("…")                     # indicate there may be more

    if errors:
        print("\nThe following URLs failed:")
        for u, msg in errors:
            print(f" • {u}: {msg}")
            # Report the error to console (CLI)
            sys.exit(1)

    # `ALL_TEXT` now contains the concatenated contents of every successful download
    # You can return it, write it to a file, feed it to another function, etc.
    return all_text1

URL_PREFIX_GH = \
    "https://raw.githubusercontent.com"
URL_PREFIX_EASYLIST = \
    "https://cdn.statically.io/gh/uBlockOrigin/uAssetsCDN/main/thirdparties"
URL_PREFIX_EASYLIST2 = \
    "https://cdn.jsdelivr.net/gh/uBlockOrigin/uAssetsCDN@main/thirdparties"
URL_PART_ADG = \
    "AdguardTeam/FiltersRegistry/master/filters"
URL_PART_EL = \
    "easylist/antiadblockfilters/refs/heads/master/antiadblockfilters"
URL_PART_BR = \
    "brave/adblock-lists/refs/heads/master/brave-lists"
URL_PART_UB = \
    "uBlockOrigin/uAssets/refs/heads/master/filters"
URL_PART_YTS = \
    "gijsdev/ublock-hide-yt-shorts/refs/heads/master"
URL_PART_1 = \
    "filter_20_Annoyances_MobileApp"
URL_PART_2 = \
    "filter_21_Annoyances_Other"
URL_PREFIX_1 = \
    "https://cdn.statically.io/gh/uBlockOrigin/uAssetsCDN/main"

# Testing list URLs
TESTING_URLS = [
    # TESTING 2026-10-09 13:05:10 +11:00
    "https://malwareworld.com/data/suspiciousDomains.txt",
    # blocklistproject - https://github.com/blocklistproject/Lists
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/abuse-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/ads-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/crypto-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/drugs-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/facebook-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/fraud-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/gambling-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/malware-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/phishing-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/ransomware-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/scam-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/tiktok-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/tracking-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/twitter-ags.txt",
    "https://raw.githubusercontent.com/blocklistproject/Lists/refs/heads/main/adguard/vaping-ags.txt",
    # hagezi - https://github.com/hagezi/dns-blocklists
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/multi.txt",
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/fake.txt",
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/hoster.txt",
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/spam-tlds.txt",
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/gambling.txt",
    "https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/social.txt",
    # HaGeZi's Pro Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_48.txt",
    # AWAvenue
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_53.txt",
    # Dan Pollock's List
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_4.txt",
    # Phishing URL Blocklist (PhishTank and OpenPhish)
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_30.txt",
    # Dandelion Sprout's Anti-Malware List
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_12.txt",
    # Scam Blocklist by DurableNapkin
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_10.txt",
    # Government Trackers
    #"https://raw.githubusercontent.com/CobraZero969/EU-Gov-Tracker-Blocklist-by-madnesscc/refs/heads/main/pihole-eu-gov.txt",
    # Bad Hosts - https://github.com/cenk/bad-hosts
    "https://github.com/cenk/bad-hosts/raw/refs/heads/main/bad-hosts-abp",
    # ShadowWhisperer Lists
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Ads",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Chat",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Cryptocurrency",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Dating",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Gambling",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Junk",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Malware",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Marketing",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Remote",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Risk",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Scam",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Shock",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Tracking",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/refs/heads/master/Lists/Typo",
    # Pyenb List
    "https://raw.githubusercontent.com/Pyenb/Pi-hole-blocklist/main/blocklist.txt",
    # Sefinek Lists
    #"https://blocklist.sefinek.net/generated/v1/adguard/dead-domains/jarelllama/dead-domains.fork.txt",
    #"https://blocklist.sefinek.net/generated/v1/adguard/drugs/blocklistproject/drugs.fork.txt",
    #"https://blocklist.sefinek.net/generated/v1/adguard/fraud/blocklistproject/hosts.fork.txt",
    #"https://blocklist.sefinek.net/generated/v1/adguard/dead-domains/jarelllama/dead-domains.fork.txt",
    #"https://blocklist.sefinek.net/generated/v1/adguard/drugs/blocklistproject/drugs.fork.txt",
    #"https://blocklist.sefinek.net/generated/v1/adguard/fraud/blocklistproject/hosts.fork.txt",
    # Optimized Big OISD
    "https://raw.githubusercontent.com/sjhgvr/oisd/main/domainswild2_big.txt",
    # Destroy Lists (official mirror)
    #"https://cdn.jsdelivr.net/gh/phishdestroy/destroylist@main/rootlist/formats/community_active/adblock.txt",
    #"https://cdn.jsdelivr.net/gh/phishdestroy/destroylist@main/rootlist/formats/primary_active/adblock.txt",
    # Destroy Lists (disabled due to errors - testing now)
    #"https://raw.githubusercontent.com/phishdestroy/destroylist/main/rootlist/formats/primary_active/adblock.txt",
    #"https://raw.githubusercontent.com/phishdestroy/destroylist/main/rootlist/formats/community_active/adblock.txt",
    #"https://raw.githubusercontent.com/phishdestroy/destroylist/main/rootlist/formats/primary_active/adblock.txt",
    #"https://raw.githubusercontent.com/phishdestroy/destroylist/main/rootlist/formats/community_active/adblock.txt",
    # 1Hosts (Lite)
    "https://badmojr.github.io/1Hosts/Lite/adblock.txt",
    # The BOG AIO List
    "https://raw.githubusercontent.com/KnightmareVIIVIIXC/AIO-Firebog-Blocklists/main/lists/aiofirebog.txt",
    # TESTING 2026-11-01 18:57:31 +11:00 ========================
    # furkan-bayrak lg-tv-blocklist
    "https://raw.githubusercontent.com/furkan-bayrak/lg-tv-blocklist/main/lists/safe-adblock.txt",
    # Perflyst and Dandelion Sprout's Smart-TV Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_7.txt",
    # HaGeZi's Xiaomi Tracker Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_60.txt",
    # HaGeZi's Windows/Office Tracker Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_63.txt",
    # HaGeZi's Vivo Tracker Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_65.txt",
    # HaGeZi's Samsung Tracker Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_61.txt",
    # HaGeZi's OPPO & Realme Tracker Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_66.txt",
    # HaGeZi's Normal Blocklist
    "https://adguardteam.github.io/HostlistsRegistry/assets/filter_34.txt"
]

print()
print('Starting Filter List downloads..')

# How many threads should run in parallel?
# NUM_WORKERS = 24
# TESTING MORE WORKERS
NUM_WORKERS = 80

# Combines the URL lists to one list of URLs
URLS = TESTING_URLS

# Sorts the combined list of URLs : 2026-03-05 15:46:19 +1100
URLS = sorted(URLS)

FILTER_LISTS = []

all_text = ''

if __name__ == "__main__":
    all_text = main()

# print(len(ALL_TEXT.splitlines()))

COMBINED = all_text

# Combines and cleans up text data
print()
print("Combining and cleaning lists..")
# COMBINED = "\n".join(FILTER_LISTS)

SKIP_PREFIXES = (
    "!", "#", "%", "&", "-", "@@",
    "[Adblock Plus", "[uBlock",
    "\ufeff", "мв", "*", "/^", ".",
)

LINES = set(LINE.strip() for LINE in COMBINED.splitlines()

            if (
                LINE.strip() and
                not LINE.startswith(SKIP_PREFIXES) and
                # is_domain(LINE) and
                # is_registered(LINE) and
                # Checks for invalid rules [new section: testing]
                (len(LINE) > 5 and '.' in LINE) and
                # not '.' not in LINE and
                # Checks length of the maximum length for a fully
                # qualified domain name (FQDN)
                (len(LINE) < 265) # and
                # is_domain(LINE)
            )
)

OUTPUT_FILE = "blocklist_combined_filterlist.txt"

# Initial write out to the file
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(sorted(LINES)))

# Force sorts and removes duplicate lines in the text file
# Read, sort, and write back to the same file
with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
    LINES = f.readlines()
# Sorts in ascending (A to Z) order
LINES.sort()

PREFIX = "||"
SUFFIX = "^"

# Keeps only seen lines (removes duplicates)
# Use a set to track seen lines and preserve order
SEEN = set()
UNIQUE_LINES = []
for LINE in LINES:
    if LINE not in SEEN:

        # LINE = LINE.strip()
        # # Formats 0.0.0.0 rules to adblock rules
        # LINE = LINE.replace("0.0.0.0 ", "||")
        # # Prefix
        # LINE = "||" + LINE
        # LINE = LINE.replace("||||","||") # Testing 2026-12-12 19:37:56 +11:00
        # # Suffix
        # LINE = LINE + '^\n'
        # LINE = LINE.replace("^^","^") # Testing 2026-12-12 19:37:56 +11:00 (Dec 12)
        # LINE = LINE.replace("^||","||") # Testing 2026-12-12 19:37:56 +11:00 (Dec 12)

        # line = line + "||"
        #LINE = f"{PREFIX}{LINE}{SUFFIX}"  # Testing 2026-12-12 19:37:56 +11:00
        #LINE = LINE + "\n\r"
        # LINE = LINE.strip()
        # LINE = "||" + LINE if not LINE.startswith("||") else LINE
        # LINE = LINE + "^" if not LINE.endswith("^") else LINE
        SEEN.add(LINE)
        # 3 lines were here.. (|| related)
        UNIQUE_LINES.append(LINE)

LAST_MODIFIED = datetime_sydney()

with open('VERSION.txt', 'r', encoding="utf-8") as f:
    VERSION = f.read().strip()

COMMENT_BLOCK = f"""[Adblock Plus 2.0]
! Title: Blocklist Combined Filterlist
! Version: {VERSION}
! Last Modified: {LAST_MODIFIED}
! Expires: 4 hours (update frequency)
! Homepage: https://github.com/hl2guide/combined-adblock-lists
! License: https://github.com/hl2guide/combined-adblock-lists?tab=MIT-1-ov-file#readme
!

!--------------------------Blocklist filtering rules-----------------------------!
"""

# Adds the comment block to start of the text file
UNIQUE_LINES.insert(0, COMMENT_BLOCK)

# Writes out the text file
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.writelines(UNIQUE_LINES)

elapsed = time.perf_counter() - start
print()
print(f"Elapsed: {elapsed:.6f} seconds")
print()
print(f"Version String: {VERSION}")
print()
print(f'Saved to: {OUTPUT_FILE}')
print()
print('Python script completed.')
print()
