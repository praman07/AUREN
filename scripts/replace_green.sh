#!/bin/sh
docker exec AUREN-frontend sh -c '
for f in /usr/share/nginx/html/assets/*.js /usr/share/nginx/html/assets/*.css /usr/share/nginx/html/assets/*.svg; do
  [ -f "$f" ] || continue
  sed -i "s/07[cC]05[fF]/0052D9/g" "$f" 2>/dev/null
  sed -i "s/06[bB]04[dD]/0052D9/g" "$f" 2>/dev/null
  sed -i "s/05963[fF]/003CAB/g" "$f" 2>/dev/null
  sed -i "s/10[dD]56[bB]/2B75FF/g" "$f" 2>/dev/null
  sed -i "s/e8f8f0/e8f2ff/g" "$f" 2>/dev/null
  sed -i "s/eaf8f1/e8f2ff/g" "$f" 2>/dev/null
  sed -i "s/f0fbf5/f4f8ff/g" "$f" 2>/dev/null
done
'
echo "SHELL SCRIPT DONE"
