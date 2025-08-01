import json
import hashlib

def md5_string(to_md5):
    return hashlib.md5(str(to_md5).encode('utf-8')).hexdigest()

def file_get_json(file_path):
    return json.loads(file_get_contents(file_path))


def file_get_contents(file_path):
    with open(file_path) as f:
        return f.read()


def file_put_contents(file_path, content):
    with open(file_path, 'w') as f:
        return f.writelines(content)
