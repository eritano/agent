"""Tests for the configuration manager module."""

import os
import pytest
from src.config import ConfigManager


class TestConfigManager:
    """Tests for ConfigManager."""
    
    def test_default_values(self):
        defaults = {"debug": False, "port": 8080, "name": "agent"}
        config = ConfigManager(defaults=defaults)
        assert config.get("debug") is False
        assert config.get("port") == 8080
        assert config.get("name") == "agent"
    
    def test_get_nonexistent_key(self):
        config = ConfigManager(defaults={})
        assert config.get("nonexistent") is None
        assert config.get("nonexistent", "default") == "default"
    
    def test_set_and_get(self):
        config = ConfigManager(defaults={})
        config.set("api_key", "secret123")
        assert config.get("api_key") == "secret123"
    
    def test_set_nested_key(self):
        config = ConfigManager(defaults={})
        config.set("database.host", "localhost")
        config.set("database.port", 5432)
        assert config.get("database.host") == "localhost"
        assert config.get("database.port") == 5432
    
    def test_get_nested_with_dot_notation(self):
        config = ConfigManager(defaults={"database": {"host": "localhost", "port": 5432}})
        assert config.get("database.host") == "localhost"
        assert config.get("database.port") == 5432
    
    def test_env_var_loading(self):
        os.environ["AGENT_DEBUG"] = "true"
        os.environ["AGENT_PORT"] = "3000"
        os.environ["AGENT_NAME"] = "test-agent"
        
        config = ConfigManager(defaults={"debug": False})
        
        assert config.get("debug") is True
        assert config.get("port") == 3000
        assert config.get("name") == "test-agent"
        
        # Cleanup
        del os.environ["AGENT_DEBUG"]
        del os.environ["AGENT_PORT"]
        del os.environ["AGENT_NAME"]
    
    def test_env_var_boolean_parsing(self):
        os.environ["AGENT_ENABLED"] = "true"
        config = ConfigManager(defaults={})
        assert config.get("enabled") is True
        del os.environ["AGENT_ENABLED"]
        
        os.environ["AGENT_DISABLED"] = "false"
        config2 = ConfigManager(defaults={})
        assert config2.get("disabled") is False
        del os.environ["AGENT_DISABLED"]
    
    def test_env_var_int_parsing(self):
        os.environ["AGENT_TIMEOUT"] = "42"
        config = ConfigManager(defaults={})
        assert config.get("timeout") == 42
        assert isinstance(config.get("timeout"), int)
        del os.environ["AGENT_TIMEOUT"]
    
    def test_env_var_float_parsing(self):
        os.environ["AGENT_RATE"] = "3.14"
        config = ConfigManager(defaults={})
        assert config.get("rate") == 3.14
        del os.environ["AGENT_RATE"]
    
    def test_env_var_list_parsing(self):
        os.environ["AGENT_HOSTS"] = "host1,host2,host3"
        config = ConfigManager(defaults={})
        result = config.get("hosts")
        assert result == ["host1", "host2", "host3"]
        del os.environ["AGENT_HOSTS"]
    
    def test_to_dict_returns_copy(self):
        config = ConfigManager(defaults={"name": "agent"})
        result = config.to_dict()
        result["name"] = "modified"
        assert config.get("name") == "agent"
    
    def test_deep_update(self):
        defaults = {"database": {"host": "localhost", "port": 5432}}
        config = ConfigManager(defaults=defaults)
        config.set("database.port", 3306)
        assert config.get("database.host") == "localhost"
        assert config.get("database.port") == 3306
    
    def test_config_file_json(self, tmp_path):
        config_file = tmp_path / "config.json"
        config_file.write_text('{"debug": true, "port": 3000}')
        
        config = ConfigManager(defaults={"debug": False}, config_path=str(config_file))
        assert config.get("debug") is True
        assert config.get("port") == 3000
    
    def test_env_overrides_file(self, tmp_path):
        config_file = tmp_path / "config.json"
        config_file.write_text('{"debug": false}')
        
        os.environ["AGENT_DEBUG"] = "true"
        config = ConfigManager(
            defaults={"debug": True},
            config_path=str(config_file)
        )
        assert config.get("debug") is True
        del os.environ["AGENT_DEBUG"]
