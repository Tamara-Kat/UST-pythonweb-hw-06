from datetime import datetime, timedelta
import random
from faker import Faker
from db import session
from models import Group, Student, Teacher, Subject, Grade

# Ініціалізуємо Faker з українською локалізацією
fake = Faker('uk_UA')

def seed_data():
    print("⏳ Починаємо заповнення бази даних випадковими даними...")
    
    # 1. Створення 3 груп
    group_names = ["КН-301", "ІПЗ-302", "КІ-303"]
    groups = [Group(name=name) for name in group_names]
    session.add_all(groups)
    session.commit()

    # 2. Створення 3-5 викладачів (робимо 5)
    teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    session.commit()

    # 3. Створення 5-8 предметів (робимо 7)
    subject_names = [
        "Вища математика", "Дискретна математика", "Програмування Python",
        "Бази даних", "Операційні системи", "Веб-розробка", "Штучний інтелект"
    ]
    subjects = [Subject(name=name, teacher=random.choice(teachers)) for name in subject_names]
    session.add_all(subjects)
    session.commit()

    # 4. Створення 30-50 студентів (робимо 45)
    students = [Student(fullname=fake.name(), group=random.choice(groups)) for _ in range(45)]
    session.add_all(students)
    session.commit()

    # 5. Створення оцінок (до 20 оцінок у кожного студента з усіх предметів)
    # Початок семестру — 90 днів тому
    start_date = datetime.now().date() - timedelta(days=90)
    
    for student in students:
        # Для кожного студента генеруємо від 12 до 20 оцінок
        for _ in range(random.randint(12, 20)):
            subject = random.choice(subjects)
            grade_value = random.randint(2, 5)  # Оцінки від 2 до 5
            
            # Випадкова дата отримання оцінки протягом останніх 90 днів
            random_days = random.randint(0, 90)
            grade_date = start_date + timedelta(days=random_days)
            
            grade = Grade(
                grade=grade_value,
                date_received=grade_date,
                student=student,
                subject=subject
            )
            session.add(grade)
            
    session.commit()
    print("🚀 Базу даних успішно заповнено тестовими даними за допомогою Faker!")

if __name__ == '__main__':
    seed_data()