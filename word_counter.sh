#!/usr/bin/env bash
set -euo pipefail

if [ $# -ne 1 ]; then
    echo "USAGE $0 filename"
    exit 1
fi

total_words=$(wc -w < $1)
printf "Total words: %d\n" $total_words

unique_words=$(tr -s '[:space:][:punct:]' '\n' < $1 | sort | uniq | wc -l)
printf "Unique words: %d\n" $unique_words

echo "Top 5 words:"
tr -s '[:space:][:punct:]' '\n' < "$1" | sort | uniq -c | sort -rn | head -5
