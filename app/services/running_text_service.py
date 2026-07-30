from app.services.mqtt_service import publish_to_mqtt

current_running_text = "HELLO"

def process_running_text(data_text: str, auth_mode: str):
    global current_running_text
    current_running_text = data_text

    mqtt_success = publish_to_mqtt(data_text)

    return {
        "status": "success",
        "message": "Berhasil mengirim running text",
        "data": {
            "text": current_running_text,
            "auth_mode": auth_mode,
            "mqtt_status": "sent" if mqtt_success else "mqtt_offline_warning"
        }
    }