import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="task_manager",
        user="postgres",
        password="Admin123456",
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            description TEXT NOT NULL,
            is_done BOOLEAN DEFAULT FALSE
        );
    """)

    connection.commit()

    def add_task(description):
        cursor.execute("INSERT INTO tasks (description) VALUES (%s);", (description,))
        connection.commit()
        print(f"В список задач добавлена задача '{description}'")

    def del_task(description):
        cursor.execute("DELETE FROM tasks WHERE description = %s;", (description,))
        connection.commit()

        if cursor.rowcount > 0:
            print(f"Задача '{description}' удалена")
        else:
            print(f"Задача '{description}' не найдена")

    def show_tasks():
        cursor.execute("SELECT * FROM tasks ORDER BY id;")
        tasks = cursor.fetchall()
        if not tasks:
            print("Список задач пуст")
        else:
            print("Список задач")
            for task in tasks:
                status = "✅" if task[2] else "❌"
                print(f"{task[0]}. {status} {task[1]}")
            print()

    def complete_task(task_id):
        cursor.execute("UPDATE tasks SET is_done = TRUE WHERE id = %s;", (task_id,))
        connection.commit()
        print(f"Задача №{task_id} отмечана выполненной")

    add_task("Купить молоко")
    add_task("Выучить PostgreSQL")
    show_tasks()
    complete_task(1)
    show_tasks()

except psycopg2.Error as error:
    print(f"Ошибка базы данных: {error}")

finally:
    if connection:
        cursor.close()
        connection.close()
        print("Соединение закрыто")
