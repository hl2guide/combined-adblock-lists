"""Checks domains from a text file and remove invalid ones."""

import re

DOMAIN_RE = re.compile(
    r'^(?!-)[a-zA-Z0-9-]{1,63}(?<!-)'   # each label: 1-63 alnum/hyphen, no leading/trailing hyphen
    r'(\.(?!-)[a-zA-Z0-9-]{1,63}(?<!-))*'  # more labels
    r'\.[a-zA-Z]{2,}$'                    # TLD: 2+ letters
)

TXT_FILES = [
            'blocklist_combined_filterlist.txt_000.txt',
            'blocklist_combined_filterlist.txt_001.txt',
            'blocklist_combined_filterlist.txt_002.txt',
            'blocklist_combined_filterlist.txt_003.txt',
            'blocklist_combined_filterlist.txt_004.txt',
            'blocklist_combined_filterlist.txt_005.txt',
            'blocklist_combined_filterlist.txt_006.txt',
            ]

for f in TXT_FILES:
    with open(f, 'r', encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    valid = [d for d in lines if DOMAIN_RE.match(d)]

    with open(f, 'w', encoding="utf-8") as f:
        f.write('\n'.join(valid) + '\n')

    print(f"{len(valid)}/{len(lines)} domains kept for {f}")
    # print(f)
