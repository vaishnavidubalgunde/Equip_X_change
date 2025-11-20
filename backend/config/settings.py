import os
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


# -------------------------
# 🔐 SECURITY CONFIGURATION
# -------------------------

# Require SECRET_KEY to exist in .env
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("ERROR: DJANGO_SECRET_KEY is missing from .env")

DEBUG = os.getenv("DJANGO_DEBUG", "True") == "True"


# -------------------------
# 🌐 ALLOWED HOSTS
# -------------------------

DEFAULT_ALLOWED_HOSTS = "localhost,127.0.0.1"

def _split_hosts(raw_hosts: str | None) -> set[str]:
    return {host.strip() for host in (raw_hosts or "").split(",") if host.strip()}

def _hosts_from_urls(urls: list[str | None]) -> set[str]:
    hosts: set[str] = set()
    for url in urls:
        if not url:
            continue
        parts = urlparse(url)
        if parts.hostname:
            hosts.add(parts.hostname)
    return hosts

_env_hosts = _split_hosts(os.getenv("DJANGO_ALLOWED_HOSTS", DEFAULT_ALLOWED_HOSTS))
_frontend_hosts = _hosts_from_urls(
    [os.getenv("FRONTEND_URL"), *(_split_hosts(os.getenv("FRONTEND_URLS")) or [])]
)
_manual_hosts = _split_hosts(os.getenv("EXTRA_ALLOWED_HOSTS"))

ALLOWED_HOSTS = sorted((_env_hosts | _frontend_hosts | _manual_hosts) - {""})


# -------------------------
# 📦 INSTALLED APPS
# -------------------------

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "corsheaders",
    "rest_framework",
    "rest_framework.authtoken",
    "users",
    "listings",
    "bookings",
    "payments",
    "ai_health",
    "sustainability",
    "blockchain_cert",
]


# -------------------------
# ⚙️ MIDDLEWARE
# -------------------------

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


ROOT_URLCONF = "config.urls"


# -------------------------
# 🎨 TEMPLATES
# -------------------------

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# -------------------------
# 🗄️ DATABASE (Secure)
# -------------------------

DB_ENGINE = os.getenv("DB_ENGINE", "sqlite").lower()

if DB_ENGINE == "sqlite":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / os.getenv("SQLITE_NAME", "db.sqlite3"),
        }
    }

else:
    # Require all Postgres environment variables
    required_pg_vars = [
        "POSTGRES_DB",
        "POSTGRES_USER",
        "POSTGRES_PASSWORD",
        "POSTGRES_HOST",
        "POSTGRES_PORT",
    ]

    for var in required_pg_vars:
        if not os.getenv(var):
            raise RuntimeError(f"ERROR: Missing database setting: {var}")

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("POSTGRES_DB"),
            "USER": os.getenv("POSTGRES_USER"),
            "PASSWORD": os.getenv("POSTGRES_PASSWORD"),
            "HOST": os.getenv("POSTGRES_HOST"),
            "PORT": os.getenv("POSTGRES_PORT"),
        }
    }


# -------------------------
# 🔑 AUTH PASSWORD VALIDATORS
# -------------------------

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# -------------------------
# 🌍 INTERNATIONALIZATION
# -------------------------

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


# -------------------------
# 📁 STATIC & MEDIA
# -------------------------

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
AUTH_USER_MODEL = "users.User"


# -------------------------
# 🛡️ REST FRAMEWORK & JWT
# -------------------------

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=int(os.getenv("ACCESS_TOKEN_MINUTES", "15"))),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=int(os.getenv("REFRESH_TOKEN_DAYS", "7"))),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}


# -------------------------
# 🌐 CORS CONFIG (Safe)
# -------------------------

default_frontend_origins = "http://localhost:5173,http://127.0.0.1:5173"
raw_frontend_origins = os.getenv("FRONTEND_URLS")

if raw_frontend_origins:
    cors_origins = raw_frontend_origins
else:
    single_origin = os.getenv("FRONTEND_URL")
    cors_origins = single_origin if single_origin else default_frontend_origins

CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in cors_origins.split(",")
    if origin.strip()
]

CORS_ALLOW_CREDENTIALS = True


# -------------------------
# 🚀 REDIS + CELERY
# -------------------------

REDIS_URL = os.getenv("REDIS_URL")
if not REDIS_URL:
    raise RuntimeError("ERROR: REDIS_URL missing in .env")

CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = REDIS_URL


# -------------------------
# 💳 STRIPE CONFIG (Sensitive)
# -------------------------

STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

if not STRIPE_SECRET_KEY:
    print("WARNING: STRIPE_SECRET_KEY is missing (Stripe disabled)")

if not STRIPE_WEBHOOK_SECRET:
    print("WARNING: STRIPE_WEBHOOK_SECRET is missing (Webhook disabled)")

STRIPE_CURRENCY = os.getenv("STRIPE_CURRENCY", "usd")


# -------------------------
# ⛓️ BLOCKCHAIN
# -------------------------

BLOCKCHAIN_LEDGER_PATH = os.getenv(
    "BLOCKCHAIN_LEDGER_PATH",
    str(BASE_DIR / "ledger" / "local_chain.json"),
)