"""Configuration management for the agent project."""

import os
from pathlib import Path
from typing import Any, Dict, Optional, Union
from .file_io import read_json, read_yaml


class ConfigManager:
    """Manage application configuration from file and environment variables.
    
    Configuration loading priority:
        1. Environment variables (highest)
        2. Config file (if provided)
        3. Default values
    
    Attributes:
        config: The current configuration dictionary.
        config_path: Path to the config file (if provided).
    """
    
    def __init__(
        self,
        defaults: Optional[Dict[str, Any]] = None,
        config_path: Optional[str] = None,
        env_prefix: str = "AGENT_"
    ):
        """Initialize the configuration manager.
        
        Args:
            defaults: Default configuration values.
            config_path: Path to a config file (JSON or YAML).
            env_prefix: Prefix for environment variables to load.
        """
        self.config: Dict[str, Any] = defaults or {}
        self.config_path = config_path
        self.env_prefix = env_prefix
        self._load_config_file()
        self._load_env_vars()
    
    def _load_config_file(self) -> None:
        """Load configuration from file if it exists."""
        if not self.config_path:
            return
        
        path = Path(self.config_path)
        if not path.exists():
            return
        
        suffix = path.suffix.lower()
        try:
            if suffix == '.json':
                file_config = read_json(self.config_path)
            elif suffix in ('.yaml', '.yml'):
                file_config = read_yaml(self.config_path)
            else:
                return
            
            self._deep_update(self.config, file_config)
        except Exception as e:
            raise ValueError(f"Failed to load config file: {e}")
    
    def _load_env_vars(self) -> None:
        """Load configuration from environment variables."""
        for key, value in os.environ.items():
            if key.startswith(self.env_prefix):
                config_key = key[len(self.env_prefix):].lower()
                if config_key:
                    self.config[config_key] = self._parse_env_value(value)
    
    def _parse_env_value(self, value: str) -> Any:
        """Parse environment variable value into appropriate Python type.
        
        Args:
            value: String value from environment variable.
            
        Returns:
            Parsed value (bool, int, float, str, or list).
        """
        # Boolean
        if value.lower() in ('true', 'yes', '1'):
            return True
        if value.lower() in ('false', 'no', '0'):
            return False
        
        # Integer
        try:
            return int(value)
        except ValueError:
            pass
        
        # Float
        try:
            return float(value)
        except ValueError:
            pass
        
        # Comma-separated list
        if ',' in value:
            return [item.strip() for item in value.split(',')]
        
        return value
    
    @staticmethod
    def _deep_update(base: Dict[str, Any], update: Dict[str, Any]) -> None:
        """Recursively update base dictionary with update dictionary.
        
        Args:
            base: Base dictionary to update.
            update: Dictionary with values to set.
        """
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                ConfigManager._deep_update(base[key], value)
            else:
                base[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value.
        
        Args:
            key: Configuration key (supports dot notation for nested keys).
            default: Default value if key is not found.
            
        Returns:
            Configuration value or default.
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> None:
        """Set a configuration value.
        
        Args:
            key: Configuration key (supports dot notation for nested keys).
            value: Value to set.
        """
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config or not isinstance(config[k], dict):
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """Return the full configuration as a dictionary.
        
        Returns:
            A copy of the current configuration.
        """
        import copy
        return copy.deepcopy(self.config)
    
    def save(self, filepath: Optional[str] = None) -> None:
        """Save current configuration to a JSON file.
        
        Args:
            filepath: Path to save to. If not provided, uses config_path.
        """
        path = filepath or self.config_path
        if not path:
            raise ValueError("No filepath provided for saving configuration")
        
        # Determine format based on file extension
        suffix = Path(path).suffix.lower()
        if suffix == '.json':
            from .file_io import write_json
            write_json(path, self.config)
        elif suffix in ('.yaml', '.yml'):
            from .file_io import write_yaml
            write_yaml(path, self.config)
        else:
            raise ValueError(f"Unsupported config format: {suffix}")
