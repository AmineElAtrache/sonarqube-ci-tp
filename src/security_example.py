"""Exemple volontairement sensible pour le TP (à ne jamais utiliser en production)."""

import hashlib


def hash_password(password):
    return hashlib.md5(password.encode("utf-8")).hexdigest()
