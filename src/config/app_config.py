import os

class AppConfig(object):
    def __init__(self, data_config):
        self.log_level = data_config.get('LOG_LEVEL', 'INFO')
        self.app_environment = data_config.get('APP_ENVIRONMENT')
        self.app_timezone = data_config.get('APP_TIMEZONE', 'Asia/Ho_Chi_Minh')
        self.server_url = data_config.get('SERVER_URL', 'http://localhost:8080')
