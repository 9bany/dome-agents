import os

class QdrantConfig(object):
    def __init__(self, data_config):
        self.qdrant_host = data_config.get('QDRANT_HOST')
        self.qdrant_port = data_config.get('QDRANT_PORT')
        self.url = f"{data_config.get('QDRANT_HOST')}:{data_config.get('QDRANT_PORT')}"
