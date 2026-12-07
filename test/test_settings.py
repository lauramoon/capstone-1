"""Tests for loading local test database settings."""

import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from test.settings import load_test_environment


class TestSettingsTestCase(TestCase):
    def test_load_test_environment_preserves_existing_settings(self):
        project_root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory(dir=project_root) as directory:
            config_path = Path(directory) / '.test-database.ini'
            config_path.write_text(
                '[postgresql]\n'
                'host = localhost\n'
                'port = 5432\n'
                'user = postgres\n'
                'password = local-password\n',
                encoding='utf-8'
            )

            with patch.dict(
                os.environ,
                {
                    'PGHOST': 'configured-host',
                    'DATABASE_URL': 'postgresql:///plant_quizzes',
                },
                clear=True
            ):
                load_test_environment(config_path)

                self.assertEqual(os.environ['PGHOST'], 'configured-host')
                self.assertEqual(os.environ['PGPORT'], '5432')
                self.assertEqual(os.environ['PGUSER'], 'postgres')
                self.assertEqual(os.environ['PGPASSWORD'], 'local-password')
                self.assertEqual(
                    os.environ['DATABASE_URL'],
                    'postgresql:///plant_quizzes'
                )