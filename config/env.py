import yaml
import os

# Configuration loader for environment settings used by tests and API clients.
class ConfigReader:

    @staticmethod
    def read_config():
        """Read and return values from the YAML configuration file."""

        config_path = os.path.join(
            os.path.dirname(__file__),
            "../config/config.yaml"
        )

        with open(config_path, "r") as file:
            return yaml.safe_load(file)