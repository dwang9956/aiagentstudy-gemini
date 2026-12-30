#!/bin/sh
set -e
# Render free web service: alpine base, download Xray, generate config from env
XRAY_VERSION="${XRAY_VERSION:-v26.10.31}"
if [ -x /usr/local/bin/xray ]; then
  cp /usr/local/bin/xray /tmp/xray
fi
if [ ! -x /tmp/xray ]; then
  wget -q -O /tmp/xray.zip "https://github.com/XTLS/Xray-core/releases/download/${XRAY_VERSION}/Xray-linux-64.zip"
  unzip -o -q /tmp/xray.zip xray -d /tmp
  chmod +x /tmp/xray
fi
PORT="${PORT:-10000}"
WS_PATH="${WS_PATH:-/ray}"
cat > /tmp/config.json <<EOF
{
  "log": {"loglevel": "warning"},
  "inbounds": [{
    "port": ${PORT},
    "listen": "0.0.0.0",
    "protocol": "vless",
    "settings": {"clients": [{"id": "${UUID}"}], "decryption": "none"},
    "streamSettings": {"network": "ws", "wsSettings": {"path": "${WS_PATH}"}}
  }],
  "outbounds": [{"protocol": "freedom", "tag": "direct"}]
}
EOF
exec /tmp/xray run -config /tmp/config.json
