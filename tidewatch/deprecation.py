"""Helpers for marking public API that is scheduled for removal."""

from __future__ import annotations

import functools
import warnings
from typing import Any, Callable, Optional


def deprecated(*, since: str, remove_in: str, replacement: Optional[str] = None) -> Callable:
    """Mark a callable or class as deprecated.

    The decorator only emits a warning; behaviour never changes. ``since`` is
    the release that introduced the deprecation, ``remove_in`` is the release
    that drops the symbol and ``replacement`` names the supported alternative.
    """

    def decorate(obj: Any) -> Any:
        name = getattr(obj, "__qualname__", getattr(obj, "__name__", str(obj)))
        message = f"{name} is deprecated since {since} and will be removed in {remove_in}."
        if replacement:
            message = f"{message} Use {replacement} instead."

        if isinstance(obj, type):
            original_init = obj.__init__

            @functools.wraps(original_init)
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                warnings.warn(message, DeprecationWarning, stacklevel=2)
                original_init(self, *args, **kwargs)

            obj.__init__ = __init__
            return obj

        @functools.wraps(obj)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            warnings.warn(message, DeprecationWarning, stacklevel=2)
            return obj(*args, **kwargs)

        return wrapper

    return decorate
