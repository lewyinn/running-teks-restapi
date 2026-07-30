import json
import paho.mqtt.client as mqtt

MQTT_BROKER = "127.0.0.1"
MQTT_PORT = 8883
MQTT_TOPIC = "alfamart/alfamart/running-teks"

def publish_to_mqtt(text_data: str) -> bool:
    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        
        client.connect(MQTT_BROKER, MQTT_PORT, keepalive=10)
        
        payload = json.dumps({"data": text_data})
        info = client.publish(MQTT_TOPIC, payload, qos=1)
        info.wait_for_publish(timeout=2)
        client.disconnect()
        
        print(f"[MQTT 8883] Berhasil kirim data ke {MQTT_TOPIC}: {payload}")
        return True
    except Exception as e:
        print(f"[MQTT 8883 Warning] Gagal konek/kirim ke MQTT broker (port 8883): {e}")
        return False
