#!/usr/bin/env python3
"""
SCOMA MQTT Keep-Alive replacement for 196 Hz tone.
Local Mosquitto on 127.0.0.1:1883.
Publish keepalive every 4 min (or on demand).
Subscribe for speaker2 status.
Do No Harm: local only, fail-closed, no external.
"""
import time
import json
from datetime import datetime
try:
    import paho.mqtt.client as mqtt
except ImportError:
    print("NEED: pip install --user paho-mqtt")
    raise SystemExit(1)

HOST = "127.0.0.1"
PORT = 1883
TOPIC_KEEPALIVE = "shepherd/scoma/keepalive"
TOPIC_STATUS = "shepherd/scoma/status"
INTERVAL_SEC = 240  # 4 minutes, matching prior tone cadence

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        client.subscribe(TOPIC_STATUS)
        print(f"Connected. Subscribed to {TOPIC_STATUS}")
    else:
        print(f"Connect failed rc={rc}")

def on_message(client, userdata, msg):
    payload = msg.payload.decode("utf-8", errors="replace")
    print(f"RX {msg.topic}: {payload}")

def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(HOST, PORT, 60)
    client.loop_start()

    try:
        while True:
            stamp = datetime.now().astimezone().isoformat(timespec="seconds")
            payload = json.dumps({
                "type": "keepalive",
                "source": "scoma",
                "ts": stamp,
                "interval_s": INTERVAL_SEC
            })
            client.publish(TOPIC_KEEPALIVE, payload, qos=1)
            print(f"TX {TOPIC_KEEPALIVE}: {payload}")
            time.sleep(INTERVAL_SEC)
    except KeyboardInterrupt:
        print("Stopped")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
