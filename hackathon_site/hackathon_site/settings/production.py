"""
Production settings for deployment to Railway/Render
"""
from . import *
import dj_database_url

# Security settings
DEBUG = False
ALLOWED_HOSTS = [
    'makeathon2026.cgcu.co.uk',
    '.railway.app',  # Railway subdomain
    '.onrender.com',  # Render subdomain
]

# Database - Use DATABASE_URL environment variable
DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}

# Static files configuration
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATIC_URL = '/static/'

# Media files configuration
MEDIA_ROOT = os.path.join(BASE_DIR, 'mediafiles')
MEDIA_URL = '/media/'

# Security settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# CORS settings for production
CORS_ORIGIN_WHITELIST = [
    'https://makeathon2026.cgcu.co.uk',
]
CORS_ORIGIN_REGEX_WHITELIST = [
    r"^https://makeathon2026\.cgcu\.co\.uk$",
]

# ReCAPTCHA - Use environment variables
RECAPTCHA_PUBLIC_KEY = os.environ.get('RECAPTCHA_PUBLIC_KEY', RECAPTCHA_TEST_PUBLIC_KEY)
RECAPTCHA_PRIVATE_KEY = os.environ.get('RECAPTCHA_PRIVATE_KEY', RECAPTCHA_TEST_PRIVATE_KEY)

# Email configuration (use environment variables)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', DEFAULT_FROM_EMAIL)
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')

# HSS URL for production
HSS_URL = "https://makeathon2026.cgcu.co.uk/"
