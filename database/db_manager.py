import sqlite3


class DatabaseManager:

    def __init__(self, db_path="pantone_colors.db"):

        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Create the table if it doesn't exist
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS anilox_flex (
                name INTEGER NOT NULL PRIMARY KEY,
                volume BLOB 
            )  
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS Castom_color_palette (
                name  TEXT NOT NULL PRIMARY KEY,
                hex_code  TEXT NOT NULL,
                base_color1   TEXT NOT NULL,
                percent_color1    REAL NOT NULL,
                base_color2   TEXT NOT NULL,
                percent_color2    REAL NOT NULL,
                base_color3   TEXT,
                percent_color3    REAL,
                base_color4   TEXT,
                percent_color4    REAL,
                description   TEXT
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS  flexo_color_palette (
                name  TEXT NOT NULL PRIMARY KEY,
                hex_code  TEXT NOT NULL,
                base_color1   TEXT NOT NULL,
                percent_color1    REAL NOT NULL,
                base_color2   TEXT NOT NULL,
                percent_color2    REAL NOT NULL,
                base_color3   TEXT,
                percent_color3    REAL,
                base_color4   TEXT,
                percent_color4    REAL,
                description   TEXT
            )
        ''')


        # Создаем таблицу для хранения названий палитр
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS palettes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        ''')

        self.conn.commit()


    def search_pantone(self, query):

        sql = """
        SELECT name
        FROM pantone_colors
        WHERE name LIKE ?
        """

        self.cursor.execute(sql,(f"%{query}%",))

        return self.cursor.fetchall()


    def get_pantone(self,name):

        self.cursor.execute(
            "SELECT * FROM pantone_colors WHERE name=?",
            (name,)
        )

        return self.cursor.fetchone()
    
    def get_all_custom_colors(self):
        self.cursor.execute("SELECT name FROM Castom_color_palette")
        all_colors = self.cursor.fetchall()
        return all_colors

    def get_all_flexo_colors(self):
        self.cursor.execute("SELECT name FROM flexo_color_palette")
        return self.cursor.fetchall()
     
    

    def get_ink_info(self, name, palette_name):
        if palette_name == "Pantone":
            queries = [
                "SELECT * FROM new_pantone_colors1 WHERE name = ?",
                "SELECT * FROM new_pantone_colors2 WHERE name = ?",
                "SELECT * FROM new_pantone_colors3 WHERE name = ?"
            ]
        elif palette_name == "Custom":
            queries = ["SELECT * FROM Castom_color_palette WHERE name = ?"]
        elif palette_name == "Flexo":
            queries = ["SELECT * FROM flexo_color_palette WHERE name = ?"]
        else:
            queries = []

        for query in queries:
            self.cursor.execute(query, (name,))
            results = self.cursor.fetchall()
            if results:
                return results[0]
        return None
    
    #1️⃣ Получить список имён (для Listbox и подсказок)    
    def get_color_names(self, palette_name, query=None):
        params = []
        where = ""
    
        if query:
            where = "WHERE name LIKE ?"
            params.append(f"%{query}%")
    
        if palette_name == "Pantone":
            result = []
            for table in ("new_pantone_colors1", "new_pantone_colors2", "new_pantone_colors3"):
                self.cursor.execute(
                    f"SELECT name FROM {table} {where}", params
                )
                result.extend(self.cursor.fetchall())
            return result
    
        if palette_name == "Custom":
            self.cursor.execute(
                f"SELECT name FROM Castom_color_palette {where}", params
            )
            return self.cursor.fetchall()
    
        if palette_name == "Flexo":
            self.cursor.execute(
                f"SELECT name FROM flexo_color_palette {where}", params
            )
            return self.cursor.fetchall()
    
        return []
#2️⃣ Получить информацию о цвете

    def get_color_info(self, palette_name, name):
        if palette_name == "Pantone":
            for table in ("new_pantone_colors1", "new_pantone_colors2", "new_pantone_colors3"):
                self.cursor.execute(
                    f"SELECT * FROM {table} WHERE name = ?", (name,)
                )
                row = self.cursor.fetchone()
                if row:
                    return row
    
        if palette_name == "Custom":
            self.cursor.execute(
                "SELECT * FROM Castom_color_palette WHERE name = ?", (name,)
            )
            return self.cursor.fetchone()
    
        if palette_name == "Flexo":
            self.cursor.execute(
                "SELECT * FROM flexo_color_palette WHERE name = ?", (name,)
            )
            return self.cursor.fetchone()
    
        return None


    def update_existing_data(self, table_name, data):
        
        # 1️⃣ Если hex_code пустой — берём старый из БД
        if not data.get('hex_code'):
            self.cursor.execute(
                f"SELECT hex_code FROM {table_name} WHERE name = ?",
                (data['name'],)
            )
            row = self.cursor.fetchone()
            if row:
                data['hex_code'] = row[0]
            else:
                messagebox.showerror("Ошибка", "Запись не найдена в базе")
                return

        # 2️⃣ UPDATE-запрос
        query = f"""
        UPDATE {table_name}
        SET hex_code = ?, base_color1 = ?, percent_color1 = ?, base_color2 = ?, percent_color2 = ?, 
            base_color3 = ?, percent_color3 = ?, base_color4 = ?, percent_color4 = ?, 
            description = ?
        WHERE name = ?
        """

        values = (
            data['hex_code'],
            data['base_color1'], data['percent_color1'],
            data['base_color2'], data['percent_color2'],
            data['base_color3'], data['percent_color3'],
            data['base_color4'], data['percent_color4'],
            data['description'],
            data['name']
        )

        self.cursor.execute(query, values)
        self.connection.commit()
        messagebox.showinfo("Успех", "Данные успешно обновлены.")
   
    
    

    def insert_new_data(self, table_name, data):
        columns = ', '.join(data.keys())
        placeholders = ', '.join('?' * len(data))
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        self.cursor.execute(query, tuple(data.values()))
        self.connection.commit()
        messagebox.showinfo("Успех", "Новый цвет успешно добавлен в базу данных.")
    
    def check_unique_name(self, name):
        query = "SELECT name FROM Castom_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        existing_names = [row[0] for row in self.cursor.fetchall()]
        return name in existing_names

    def check_unique_name_flex(self, name):
        query = "SELECT name FROM flexo_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        existing_names = [row[0] for row in self.cursor.fetchall()]
        return name in existing_names
    
    def delete_castom_color(self, name):
        self.cursor.execute('''
            DELETE FROM Castom_color_palette
            WHERE name = ?
        ''', (name,))
        self.connection.commit()

    def delete_flexo_color(self, name):
        self.cursor.execute('''
            DELETE FROM flexo_color_palette
            WHERE name = ?
        ''', (name,))
        self.connection.commit()

    def close_connection(self):
        self.connection.close()
