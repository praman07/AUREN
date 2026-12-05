#!/bin/sh
for f in /usr/share/nginx/html/assets/*.js; do
  sed -i 's|https://github.com/Tencent/AUREN|javascript:void(0)|g' "$f"
  sed -i 's|https://github.com/Tencent|javascript:void(0)|g' "$f"
  sed -i 's|https://auren.weixin.qq.com/docs/|javascript:void(0)|g' "$f"
  sed -i 's|https://auren.weixin.qq.com|javascript:void(0)|g' "$f"
  sed -i 's|auren.weixin.qq.com|localhost|g' "$f"
  sed -i 's|GitHub|AUREN|g' "$f"
  sed -i 's|AUREN|AUREN|g' "$f"
  sed -i 's|auren|auren|g' "$f"
  sed -i 's|07c05f|0052d9|g' "$f"
  sed -i 's|06b04d|003cab|g' "$f"
  sed -i 's|#07c05f|#0052d9|g' "$f"
  sed -i 's|#06b04d|#003cab|g' "$f"
done

for f in /usr/share/nginx/html/assets/*.css; do
  sed -i 's|07c05f|0052d9|g' "$f"
  sed -i 's|06b04d|003cab|g' "$f"
  sed -i 's|#07c05f|#0052d9|g' "$f"
  sed -i 's|#06b04d|#003cab|g' "$f"
done

sed -i 's|AUREN|AUREN|g' /usr/share/nginx/html/index.html
sed -i 's|auren|auren|g' /usr/share/nginx/html/index.html
echo "SUCCESS"
