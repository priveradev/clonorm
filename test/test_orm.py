import pytest
from yaml import safe_load
from utils.loader import ModelLoader


@pytest.fixture()
def testing_models():
    definition_models_path = 'test/data/testing_models.yml'
    with open(definition_models_path, 'r') as file:
        return definition_models_path, safe_load(file)


def test_model_loader(testing_models):
    definition_models_path, data = testing_models
    model = ModelLoader(definition_models_path)
    for key, value in data.items():
        assert getattr(model, key) == value