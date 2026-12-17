#!/usr/bin/env python3
"""WonderPi UDP discovery for the TonyPi service on Quectel Pi M2."""
import ipaddress
import json
import logging
import subprocess
import socket
import threading
import time

MAGIC = b"LOBOT_NET_DISCOVER"
IDENTITY = b"TonyPi_2.0:9EDA6057"
APP_PORT = 9025
ANNOUNCE_INTERVAL = 1.0
MAX_ANNOUNCE_HOSTS = 1024

def wlan_interfaces():
    interfaces = json.loads(subprocess.check_output(
        ["ip", "-j", "-4", "addr", "show", "dev", "wlan0"], text=True
    ))
    return [
        ipaddress.ip_interface("{}/{}".format(info["local"], info["prefixlen"]))
        for interface in interfaces
        for info in interface["addr_info"]
        if info["family"] == "inet"
    ]


def peer_on_wlan(peer):
    try:
        address = ipaddress.ip_address(peer)
        return any(address in iface.network for iface in wlan_interfaces())
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as exc:
        logging.error("Unable to determine WLAN network: %s", exc)
        return False


def announce_loop(sock):
    # Some hotspots (e.g. iPhone Personal Hotspot) drop client-to-client
    # broadcasts, so the app's discovery request never arrives. Unicast the
    # reply to every host on the WLAN subnet so a searching app still sees it.
    while True:
        try:
            for iface in wlan_interfaces():
                if iface.network.num_addresses > MAX_ANNOUNCE_HOSTS:
                    continue
                for host in iface.network.hosts():
                    if host != iface.ip:
                        try:
                            sock.sendto(IDENTITY, (str(host), APP_PORT))
                        except OSError:
                            pass
        except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as exc:
            logging.error("Announcement failed: %s", exc)
        time.sleep(ANNOUNCE_INTERVAL)


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", 9027))
logging.info("WonderPi discovery ready on UDP 9027")
threading.Thread(target=announce_loop, args=(sock,), daemon=True).start()
last_log = 0.0
while True:
    data, peer = sock.recvfrom(512)
    if data == MAGIC and peer_on_wlan(peer[0]):
        sock.sendto(IDENTITY, peer)
        if time.monotonic() - last_log > 60:
            logging.info("replied %s to %s:%s", IDENTITY.decode(), peer[0], peer[1])
            last_log = time.monotonic()
