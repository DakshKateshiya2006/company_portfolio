from company_portfolio.settings.base import *

DEBUG = True
ALLOWED_HOSTS = ['*']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

INSTALLED_APPS += [
    'django.contrib.sites',
    'django.contrib.sitemaps',
]

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

