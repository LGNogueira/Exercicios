import mysql.connector

# ===================================
# CLASSE BANCO (CONEXÃO)
# ===================================


class Banco:
    def conectar(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",        # coloque seu usuário
            password="",        # coloque sua senha
            database="protutoria"
        )


# ===================================
# CLASSE PROFESSOR (OBJETO)
# ===================================
class Professor:
    def __init__(self, id, matricula, nome, disciplina):
        self.id = id
        self.matricula = matricula
        self.nome = nome
        self.disciplina = disciplina


# ===================================
# CLASSE PROFESSOR DAO (CRUD)
# ===================================
class ProfessorDAO:
    def __init__(self):
        self.banco = Banco()

    # CREATE
    def cadastrar(self, professor):
        con = self.banco.conectar()
        cursor = con.cursor()

        sql = """
            INSERT INTO professores (id, matricula, nome, disciplina)
            VALUES (%s, %s, %s, %s)
        """
        valores = (professor.id, professor.matricula,
                   professor.nome, professor.disciplina)

        cursor.execute(sql, valores)
        con.commit()
        con.close()

    # DELETE por matrícula
    def deletar(self, matricula):
        con = self.banco.conectar()
        cursor = con.cursor()

        sql = "DELETE FROM professores WHERE matricula = %s"
        cursor.execute(sql, (matricula,))
        con.commit()

        deletado = cursor.rowcount > 0
        con.close()
        return deletado

    # LISTAR tudo
    def listar_todos(self):
        con = self.banco.conectar()
        cursor = con.cursor()

        cursor.execute("SELECT * FROM professores")
        professores = cursor.fetchall()
        con.close()
        return professores

    # BUSCAR por matrícula
    def buscar_por_matricula(self, matricula):
        con = self.banco.conectar()
        cursor = con.cursor()

        sql = "SELECT * FROM professores WHERE matricula = %s"
        cursor.execute(sql, (matricula,))
        professor = cursor.fetchone()

        con.close()
        return professor


# ===================================
# CLASSE SISTEMA (MENU)
# ===================================
class Sistema:
    def __init__(self):
        self.dao = ProfessorDAO()

    def cadastrar(self):
        print("\n--- CADASTRAR PROFESSOR ---")
        id_prof = int(input("ID: "))
        matricula = input("Matrícula: ")
        nome = input("Nome: ")
        disciplina = input("Disciplina: ")

        prof = Professor(id_prof, matricula, nome, disciplina)
        self.dao.cadastrar(prof)

        print("\nProfessor cadastrado com sucesso!\n")

    def deletar(self):
        print("\n--- DELETAR PROFESSOR ---")
        matricula = input("Matrícula: ")

        if self.dao.deletar(matricula):
            print("\nProfessor deletado com sucesso!\n")
        else:
            print("\nNenhum professor encontrado com essa matrícula.\n")

    def listar_todos(self):
        print("\n--- LISTA DE PROFESSORES ---")
        professores = self.dao.listar_todos()

        for p in professores:
            print(
                f"ID: {p[0]}, Matrícula: {p[1]}, Nome: {p[2]}, Disciplina: {p[3]}")

        print()

    def listar_por_matricula(self):
        print("\n--- BUSCAR PROFESSOR ---")
        matricula = input("Matrícula: ")

        p = self.dao.buscar_por_matricula(matricula)

        if p:
            print(
                f"\nID: {p[0]}\nMatrícula: {p[1]}\nNome: {p[2]}\nDisciplina: {p[3]}\n")
        else:
            print("\nNenhum professor encontrado.\n")

    def menu(self):
        while True:
            print("========= SISTEMA PROTUTORIA (POO) =========")
            print("1 - Cadastrar professor")
            print("2 - Deletar professor")
            print("3 - Listar todos")
            print("4 - Listar por matrícula")
            print("5 - Sair")
            opc = input("Escolha: ")

            if opc == "1":
                self.cadastrar()
            elif opc == "2":
                self.deletar()
            elif opc == "3":
                self.listar_todos()
            elif opc == "4":
                self.listar_por_matricula()
            elif opc == "5":
                print("Saindo do sistema...")
                break
            else:
                print("Opção inválida!\n")


# ===================================
# EXECUTAR O PROGRAMA
# ===================================
sistema = Sistema()
sistema.menu()
