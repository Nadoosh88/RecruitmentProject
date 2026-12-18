# Source - https://stackoverflow.com/a/72696363
# Posted by Prashant Arya
# Retrieved 2026-09-09, License - CC BY-SA 4.0

from .celery import app as celery_app

__all__ = ('celery_app',)
