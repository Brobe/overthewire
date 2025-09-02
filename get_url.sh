#!/bin/bash

url="$1"

# Extract Level Goal paragraph (between <h2 id="level-goal"> and next <h2>)
level_goal=$(curl -s "$url" | \
  sed -n '/<h2 id="level-goal">/,/<h2 id=/p' | \
  sed -n '/<p>/,/<\/p>/p' | \
  sed -e 's/<[^>]*>//g' -e 's/^[[:space:]]*//' -e '/^$/d')

# Extract Commands paragraph (the <p> right after commands <h2>)
commands=$(curl -s "$url" | \
  sed -n '/<h2 id="commands-you-may-need-to-solve-this-level">/,/<\/p>/p' | \
  sed -n '/<p>/,/<\/p>/p' | \
  sed -e 's/<[^>]*>//g' -e 's/^[[:space:]]*//' -e '/^$/d' | \
  tr '\n' ' ' | sed 's/ *, */, /g' | sed 's/ *$//')

echo "Level Goal"
echo
echo "$level_goal"
echo
echo "Commands you may need to solve this level"
echo
echo "$commands"
