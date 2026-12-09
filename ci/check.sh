#!/usr/bin/env bash
set -o pipefail

title="$1"
shift

{
  echo "## $title"
  echo
  echo "\`$*\`"
  echo
  echo '```text'
} >> details.md

"$@" 2>&1 | tee -a details.md
code=$?

{
  echo '```'
  echo
  echo "Код возврата: $code"
  echo
} >> details.md

if [ "$code" -eq 0 ]; then
  echo "| $title | \`$*\` | OK |" >> summary.md
else
  echo "| $title | \`$*\` | ОШИБКА ($code) |" >> summary.md
fi

exit "$code"
