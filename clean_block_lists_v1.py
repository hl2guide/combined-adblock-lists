"""Checks domains from a text file and remove invalid ones."""

import re

DOMAIN_RE = re.compile(
    r'^(?!-)[a-zA-Z0-9-]{1,63}(?<!-)'   # each label: 1-63 alnum/hyphen, no leading/trailing hyphen
    r'(\.(?!-)[a-zA-Z0-9-]{1,63}(?<!-))*'  # more labels
    r'\.[a-zA-Z]{2,}$'                    # TLD: 2+ letters
    r'(?:\|\|)?'
    r'[a-zA-Z0-9*.-]+'
    r'(?:\^|\|)?'
    r'(?:\$[\w~=,|\'-]+)?'
)

TXT_FILES = [
            'blocklist_combined_filterlist.txt_000.txt',
            'blocklist_combined_filterlist.txt_001.txt',
            'blocklist_combined_filterlist.txt_002.txt',
            'blocklist_combined_filterlist.txt_003.txt',
            'blocklist_combined_filterlist.txt_004.txt',
            'blocklist_combined_filterlist.txt_005.txt'
            # 'blocklist_combined_filterlist.txt_006.txt',
            ]

for filepath in TXT_FILES:
    with open(filepath, 'r', encoding="utf-8") as fh:
        lines = [line.strip() for line in fh if line.strip()]

    valid = [d for d in lines if DOMAIN_RE.match(d)]

    with open(filepath, 'w', encoding="utf-8") as fh:
        fh.write('\n'.join(valid) + '\n')

    print(f"{len(valid)}/{len(lines)} domains kept for {filepath}")
    # print(f)
