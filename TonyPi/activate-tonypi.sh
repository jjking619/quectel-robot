#!/bin/sh
. /home/pi/TonyPi/.venv/bin/activate
export LD_LIBRARY_PATH="/home/pi/TonyPi/.venv/lib/python3.12/site-packages${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export PYTHONPATH="/home/pi/TonyPi/HiwonderSDK:/home/pi/TonyPi${PYTHONPATH:+:$PYTHONPATH}"
