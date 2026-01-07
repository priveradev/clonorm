from yaml import safe_load
from typing import Dict


class ModelLoader:
    def __init__(self, path:str, format='yml'):
        loaders = {
            'yml': self._load_yml,
            'prisma': self._load_prisma,
        }
        loader = loaders.get(format)
        if not loader:
            raise ValueError('model definition data format is not supported')
        else:
            with open(path, 'r') as fl:
                raw = fl.read()
            data = loader(raw)
            for k, v in data.items():
                setattr(self, k, v)

    def _load_yml(self, txt:str)->Dict:
        return safe_load(txt)

    def _load_prisma(self, txt:str)->Dict:
        # todo: implement this
        return {}