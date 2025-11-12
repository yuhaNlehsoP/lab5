import time
from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError

class Command(BaseCommand):
    """Django команда для ожидания готовности базы данных"""

    def handle(self, *args, **options):
        self.stdout.write('Ожидание базы данных...')
        db_conn = None
        
        for i in range(30):
            try:
                db_conn = connections['default']
                db_conn.cursor()
                self.stdout.write(self.style.SUCCESS('База данных доступна!'))
                return
            except OperationalError as e:
                if i == 29:
                    self.stdout.write(
                        self.style.ERROR(f'Не удалось подключиться к базе данных: {e}')
                    )
                    raise
                self.stdout.write(f'База данных недоступна, попытка {i+1}/30...')
                time.sleep(2)