import os
from pkg_resources import iter_entry_points
from .utils import trace


def find_matching_entrypoint(path, entrypoint):
    trace('looking for ep', entrypoint, path)
