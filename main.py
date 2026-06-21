import argparse
from db import session
from models import Teacher, Group

def get_all_teachers():
    teachers = session.query(Teacher).all()
    for t in teachers:
        print(print_format(t))

def create_teacher(name):
    teacher = Teacher(fullname=name)
    session.add(teacher)
    session.commit()
    print(f"✅ Викладача '{name}' успішно створено з ID: {teacher.id}")

def update_teacher(id_, name):
    teacher = session.query(Teacher).filter(Teacher.id == id_).first()
    if teacher:
        teacher.fullname = name
        session.commit()
        print(f"🔄 Дані викладача з ID {id_} оновлено на '{name}'")
    else:
        print(f"❌ Викладача з ID {id_} не знайдено")

def remove_teacher(id_):
    teacher = session.query(Teacher).filter(Teacher.id == id_).first()
    if teacher:
        session.delete(teacher)
        session.commit()
        print(f"🗑️ Викладача з ID {id_} успішно видалено (разом з його предметами та оцінками завдяки CASCADE)")
    else:
        print(f"❌ Викладача з ID {id_} не знайдено")

# --- БОНУС: Логіка для груп (Group) ---
def get_all_groups():
    groups = session.query(Group).all()
    for g in groups:
        print(f"ID: {g.id} | Назва: {g.name}")

def create_group(name):
    group = Group(name=name)
    session.add(group)
    session.commit()
    print(f"✅ Групу '{name}' успішно створено з ID: {group.id}")

def print_format(teacher):
    return f"ID: {teacher.id} | Викладач: {teacher.fullname}"

def main():
    parser = argparse.ArgumentParser(description="CLI програма для CRUD операцій із базою даних")
    
    # Додаємо обов'язкові аргументи з ТЗ (action та model)
    parser.add_argument("-a", "--action", choices=["create", "list", "update", "remove"], required=True, help="CRUD операція")
    parser.add_argument("-m", "--model", choices=["Teacher", "Group"], required=True, help="Модель, над якою проводиться операція")
    
    # Додаткові аргументи для передачі даних
    parser.add_argument("-n", "--name", help="Ім'я викладача або назва групи")
    parser.add_argument("--id", type=int, help="ID запису для оновлення або видалення")
    
    args = parser.parse_args()

    # Робота з моделлю Teacher
    if args.model == "Teacher":
        if args.action == "list":
            get_all_teachers()
        elif args.action == "create":
            if not args.name:
                print("❌ Помилка: Для створення викладача потрібно вказати ім'я за допомогою -n або --name")
                return
            create_teacher(args.name)
        elif args.action == "update":
            if not args.id or not args.name:
                print("❌ Помилка: Для оновлення потрібні --id та -n")
                return
            update_teacher(args.id, args.name)
        elif args.action == "remove":
            if not args.id:
                print("❌ Помилка: Для видалення потрібно вказати --id")
                return
            remove_teacher(args.id)

    # Робота з моделлю Group
    elif args.model == "Group":
        if args.action == "list":
            get_all_groups()
        elif args.action == "create":
            if not args.name:
                print("❌ Помилка: Для створення групи потрібна назва -n")
                return
            create_group(args.name)
        else:
            print("💡 Для моделі Group у цьому демо реалізовано лише 'list' та 'create'")

if __name__ == "__main__":
    main()