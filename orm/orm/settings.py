from pathlib import Path
import sys,os
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))
 
# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-s6&*c@7##lqp*pq_wovvrvb03r9979fjsty=n*n@v5*7lge&lr'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True
 

# Application definition

INSTALLED_APPS = [
    'apps.app1',
]
  
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
 


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'zh-hans'

TIME_ZONE = 'Asia/Shanghai'

USE_I18N = True

USE_TZ = False

 

# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
