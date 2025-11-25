import sqlite3
import hashlib
import datetime
import logging
import os
from getpass import getpass

# ====================== LOGGING CONFIG ==========================
logging.basicConfig(
    filename="taskmanager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ====================== DATABASE MANAGER ==========================
class Database:
    def _init_(self, db_name="taskmanager.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                created_at TEXT NOT NULL,
                completed INTEGER DEFAULT 0,
                FOREIGN KEY(user_id) REFERENCES users(id)
            );
        """)

        self.conn.commit()

    def execute(self, query, params=()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        self.conn.commit()
        return cursor

# ====================== UTILS ==========================

def hash_password(password: str) -> str:
    """Return encrypted SHA256 password."""
    return hashlib.sha256(password.encode()).hexdigest()

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# ====================== USER MODEL ==========================
class User:
    def _init_(self, db: Database):
        self.db = db

    def create_user(self, username: str, password: str):
        hashed = hash_password(password)
        try:
            self.db.execute(
                "INSERT INTO users(username, password) VALUES (?, ?)",
                (username, hashed)
            )
            logging.info(f"Usuario creado: {username}")
            return True
        except sqlite3.IntegrityError:
            return False

    def authenticate(self, username: str, password: str):
        hashed = hash_password(password)
        result = self.db.execute(
            "SELECT id FROM users WHERE username=? AND password=?",
            (username, hashed)
        ).fetchone()
        return result[0] if result else None

# ====================== TASK MANAGER ==========================
class TaskManager:
    def _init_(self, db: Database, user_id: int):
        self.db = db
        self.user_id = user_id

    def create_task(self, title: str, description: str):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.db.execute("""
            INSERT INTO tasks(user_id, title, description, created_at)
            VALUES (?, ?, ?, ?)
        """, (self.user_id, title, description, now))
        logging.info(f"Tarea creada por usuario {self.user_id}: {title}")

    def list_tasks(self):
        tasks = self.db.execute("""
            SELECT id, title, description, created_at, completed
            FROM tasks WHERE user_id=?
        """, (self.user_id,)).fetchall()

        return tasks

    def complete_task(self, task_id: int):
        self.db.execute("""
            UPDATE tasks SET completed=1 WHERE id=? AND user_id=?
        """, (task_id, self.user_id))
        logging.info(f"Usuario {self.user_id} completó tarea {task_id}")

    def delete_task(self, task_id: int):
        self.db.execute("""
            DELETE FROM tasks WHERE id=? AND user_id=?
        """, (task_id, self.user_id))
        logging.info(f"Usuario {self.user_id} eliminó tarea {task_id}")

# ====================== MAIN APPLICATION ==========================
class Application:
    def _init_(self):
        self.db = Database()
        self.user_model = User(self.db)
        self.logged_user_id = None

    # ---------------- LOGIN / REGISTER ----------------
    def register(self):
        clear_screen()
        print("=== Registro de Usuario ===")
        username = input("Ingrese nombre de usuario: ")
        password = getpass("Ingrese contraseña: ")

        if self.user_model.create_user(username, password):
            print("✔ Usuario creado correctamente.\n")
        else:
            print("✖ El usuario ya existe.\n")

    def login(self):
        clear_screen()
        print("=== Inicio de Sesión ===")
        username = input("Usuario: ")
        password = getpass("Contraseña: ")

        user_id = self.user_model.authenticate(username, password)
        if user_id:
            self.logged_user_id = user_id
            print(f"\n✔ Bienvenido, {username}.\n")
            self.task_menu()
        else:
            print("\n✖ Usuario o contraseña incorrectos.\n")

    # ---------------- TASK MENU ----------------
    def task_menu(self):
        task_manager = TaskManager(self.db, self.logged_user_id)

        while True:
            print("=== Gestor de Tareas ===")
            print("1. Crear tarea")
            print("2. Ver tareas")
            print("3. Completar tarea")
            print("4. Eliminar tarea")
            print("5. Cerrar sesión")

            choice = input("Seleccione una opción: ")

            if choice == "1":
                title = input("Título: ")
                desc = input("Descripción: ")
                task_manager.create_task(title, desc)
                print("✔ Tarea creada.\n")

            elif choice == "2":
                tasks = task_manager.list_tasks()
                print("\n=== Lista de Tareas ===")
                for t in tasks:
                    status = "✔" if t[4] else "✖"
                    print(f"[{status}] ID:{t[0]} | {t[1]} - {t[2]} ({t[3]})")
                print()

            elif choice == "3":
                task_id = int(input("ID de tarea a completar: "))
                task_manager.complete_task(task_id)
                print("✔ Tarea completada.\n")

            elif choice == "4":
                task_id = int(input("ID de tarea a eliminar: "))
                task_manager.delete_task(task_id)
                print("✔ Tarea eliminada.\n")

            elif choice == "5":
                clear_screen()
                print("Sesión cerrada.\n")
                break

            else:
                print("Opción inválida.\n")

    # ---------------- MAIN MENU ----------------
    def run(self):
        while True:
            print("=== TaskManager Pro ===")
            print("1. Registrarse")
            print("2. Iniciar sesión")
            print("3. Salir")

            choice = input("Seleccione una opción: ")

            if choice == "1":
                self.register()
            elif choice == "2":
                self.login()
            elif choice == "3":
                print("\nHasta luego.")
                break
            else:
                print("Opción inválida.\n")

# ====================== RUN APP ==========================
if __name__ == "_main_":
    app = Application()
    app.run()