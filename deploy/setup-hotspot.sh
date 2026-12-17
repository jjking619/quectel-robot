#!/bin/sh
set -eu
: "${AP_PASSWORD:?Set AP_PASSWORD to the Wi-Fi password}"
if nmcli -t -f NAME connection show | grep -Fxq tonypi-ap; then
    nmcli connection delete tonypi-ap
fi
nmcli connection add type wifi ifname wlan0 con-name tonypi-ap autoconnect yes ssid HW-9EDA6057
nmcli connection modify tonypi-ap     802-11-wireless.mode ap     802-11-wireless.band bg     802-11-wireless.channel 6     802-11-wireless-security.key-mgmt wpa-psk     802-11-wireless-security.psk "${AP_PASSWORD}"     802-11-wireless-security.pmf 1     802-11-wireless-security.proto rsn     802-11-wireless-security.pairwise ccmp     802-11-wireless-security.group ccmp     ipv4.method shared     ipv4.addresses 192.168.149.1/24     ipv6.method disabled
nmcli connection up tonypi-ap
