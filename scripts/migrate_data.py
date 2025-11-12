import os
import sys
import django
import sqlite3

# Добавляем путь к проекту в Python path
project_path = '/app'
sys.path.append(project_path)

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'haslafilms.settings')
django.setup()

from movie_app.models import Movie

def migrate_sqlite_to_postgres():
    """Переносит данные из SQLite в PostgreSQL"""
    
    print("🔄 Начинаем миграцию данных из SQLite в PostgreSQL...")
    
    # Проверяем существует ли файл SQLite
    sqlite_path = '/app/db.sqlite3'
    if not os.path.exists(sqlite_path):
        print("❌ Файл db.sqlite3 не найден. Пропускаем миграцию.")
        return
    
    # Подключаемся к SQLite
    sqlite_conn = sqlite3.connect(sqlite_path)
    sqlite_cursor = sqlite_conn.cursor()
    
    # Получаем все фильмы из SQLite
    sqlite_cursor.execute('SELECT * FROM movie_app_movie')
    sqlite_movies = sqlite_cursor.fetchall()
    
    print(f"📊 Найдено {len(sqlite_movies)} фильмов в SQLite")
    
    # Переносим данные
    migrated_count = 0
    skipped_count = 0
    
    for movie in sqlite_movies:
        try:
            # Распаковываем данные (порядок полей как в модели)
            movie_data = {
                'title': movie[1],
                'director': movie[2],
                'year': movie[3],
                'genre': movie[4],
                'duration': movie[5],
                'rating': movie[6],
                'description': movie[7],
                'cast': movie[8],
                'image_url': movie[9] or '',
            }
            
            # Проверяем дубликаты
            if not Movie.objects.filter(
                title=movie_data['title'],
                director=movie_data['director'], 
                year=movie_data['year']
            ).exists():
                
                # Создаем запись в PostgreSQL
                Movie.objects.create(**movie_data)
                migrated_count += 1
                print(f"✅ Мигрирован: {movie_data['title']}")
            else:
                skipped_count += 1
                print(f"⏭️  Пропущен (дубликат): {movie_data['title']}")
        except Exception as e:
            print(f"❌ Ошибка при миграции фильма: {e}")
            continue
    
    sqlite_conn.close()
    print(f"🎉 Миграция завершена!")
    print(f"📈 Успешно мигрировано: {migrated_count} фильмов")
    print(f"⏭️  Пропущено (дубликаты): {skipped_count} фильмов")

if __name__ == '__main__':
    migrate_sqlite_to_postgres()