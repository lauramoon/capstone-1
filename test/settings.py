"""Local settings used when running the test suite."""

import os
from configparser import ConfigParser
from pathlib import Path


def load_test_environment(config_path=None):
    """Load PostgreSQL connection settings from the optional local config."""
    if config_path is None:
        config_path = Path(__file__).resolve().parents[1] / '.test-database.ini'
    else:
        config_path = Path(config_path)
    if not config_path.exists():
        return

    config = ConfigParser(interpolation=None)
    config.read(config_path, encoding='utf-8')
    if not config.has_section('postgresql'):
        raise ValueError(f'{config_path} must contain a [postgresql] section')

    environment_names = {
        'host': 'PGHOST',
        'port': 'PGPORT',
        'user': 'PGUSER',
        'password': 'PGPASSWORD',
    }
    settings = config['postgresql']
    for setting, environment_name in environment_names.items():
        value = settings.get(setting)
        if value:
            os.environ.setdefault(environment_name, value)