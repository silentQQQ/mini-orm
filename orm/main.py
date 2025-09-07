import os
import sys
import django
from pathlib import Path
 

base_dir = str(Path(__file__).resolve().parent)
if base_dir.lower() not in sys.path:
    sys.path.append(base_dir)
 
# 行是必须的
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm.settings")
django.setup()

from apps.app1.models import Book

import time
import random
import threading

if __name__ == '__main__':
    book = Book(title='Python', price=100, author='Wang',pub_date='2021-11-01')
    book.save()
    print(book.pk)
    