"""Exception hierarchy used across the toolkit."""


class TidewatchError(Exception):
    """Base class for every error raised by tidewatch."""


class ConfigError(TidewatchError):
    """Raised when a configuration document cannot be decoded."""


class TransportError(TidewatchError):
    """Raised when a sink cannot reach its destination."""
