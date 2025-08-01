import os

class OpenAIConfig(object):
    def __init__(self, data_config):
        self.openai_api_key = data_config.get('OPENAI_API_KEY')
