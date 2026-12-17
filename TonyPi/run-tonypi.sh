#!/bin/sh
set -e
. /home/pi/TonyPi/activate-tonypi.sh
cd /home/pi/TonyPi
exec python -u TonyPi.py
