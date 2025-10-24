import yaml

def read(yaml_path):
    with open(yaml_path, encoding="utf-8") as f:
        return yaml.safe_load(f)