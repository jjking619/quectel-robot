import os
import yaml
lab_file_path = '/home/pi/TonyPi/lab_config.yaml'
servo_file_path = '/home/pi/TonyPi/servo_config.yaml'

def get_yaml_data(yaml_file):
    if yaml_file == "/boot/camera_setting.yaml":
        yaml_file = os.environ.get("TONYPI_CAMERA_SETTINGS", "/home/pi/TonyPi/camera_setting.yaml")
    file = open(yaml_file, 'r', encoding='utf-8')
    file_data = file.read()
    file.close()
    
    data = yaml.load(file_data, Loader=yaml.FullLoader)
    
    return data

def save_yaml_data(data, yaml_file):
    if yaml_file == "/boot/camera_setting.yaml":
        yaml_file = os.environ.get("TONYPI_CAMERA_SETTINGS", "/home/pi/TonyPi/camera_setting.yaml")
    file = open(yaml_file, 'w', encoding='utf-8')
    yaml.dump(data, file)
    file.close()