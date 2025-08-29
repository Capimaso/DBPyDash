from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base
from tkinter import *
from tkinter import messagebox
import os
window = Tk();
os.makedirs(os.path.join(os.path.dirname(__file__), 'DB'), exist_ok=True);
dbPath = f'sqlite:///{os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DB"), "meubanco.db")}';
db = create_engine(dbPath);
Session = sessionmaker(bind=db);
session = Session();
Base = declarative_base();

class Aluno(Base):
    __tablename__ = "alunos"
    id   = Column('id', Integer, primary_key=True, autoincrement=True);
    nome = Column('nome', String);
    #trancado = Column('trancado', Boolean);
    curso = Column('curso', String);

    def __init__(self, nome, curso): 
        self.nome = nome;
        self.curso = curso;

class Curso(Base):
    __tablename__ = "cursos"
    id       = Column('id', Integer, primary_key=True, autoincrement=True);
    nome     = Column('nome', String);
    qtde_sem = Column('qtde_sem', Integer);
    #aluno    = Column('aluno', ForeignKey('alunos.id'));

    def __init__(self, nome, qtde_sem):
        self.nome     = nome;
        self.qtde_sem = qtde_sem;
        #self.aluno    = aluno;

Base.metadata.create_all(bind=db);



def menu(win): 
    win.destroy();
    window = Tk();
    window.geometry('1000x600+500+200');
    window.title('Banco Digital');
    window.configure(bg='lightblue')
    frame = Frame(bg='black');
    frame.grid(row=1, column=0, sticky='w', padx=10);
    tTitle = Label(window, text='Bem-Vindo ao Banco Digital', bg='lightblue', font=('Arial', 24, 'bold'));
    tTitle.grid(row=0, column=0, pady= 30, sticky='we', padx=10);
    tID = Label(frame, text='  Matrícula  ', bg='white', font=('Arial', 14, 'bold'), borderwidth=2, relief='solid');
    tID.grid(row=1, column=1, sticky='we');
    tNome = Label(frame, text='  Nome  ', bg='white', font=('Arial', 14, 'bold'), borderwidth=2, relief='solid');
    tNome.grid(row=1, column=2, sticky='we');
    tCurso = Label(frame, text='  Curso  ', bg='white', font=('Arial', 14, 'bold'), borderwidth=2, relief='solid');
    tCurso.grid(row=1, column=3, sticky='we');
    k = 2;
    lCurso = '';
    for i in session.query(Curso).all():
        lCurso += f" [{i.nome}] "
        for j in session.query(Aluno).filter_by(curso=i.nome).all():
            tlID = Label(frame, text=j.id, bg='white', font=('Arial', 14), borderwidth=2, relief='solid');
            tlID.grid(row=k, column=1, sticky='we');
            tlNome = Label(frame, text=j.nome, bg='white', font=('Arial', 14), borderwidth=2, relief='solid');
            tlNome.grid(row=k, column=2, sticky='we');
            tlCurso = Label(frame, text=i.nome, bg='white', font=('Arial', 14), borderwidth=2, relief='solid');
            tlCurso.grid(row=k, column=3, sticky='we');
            k += 1;
    tCursoG = Label(window, text=f'Cursos:{lCurso}', bg='lightblue', font=('Arial', 14));
    tCursoG.grid(row=k+1, column=0, pady= 30, sticky='w', padx=10);
    bRegisterA = Button(window, text='Registrar aluno', bg='black', fg='white', font=('Arial', 16), command=lambda: registerAluno(window));
    bRegisterA.grid(row=k+2, column=0, sticky='we', pady=20, padx=10);
    bRegisterC = Button(window, text='Registrar curso', bg='black', fg='white', font=('Arial', 16), command=lambda: registerCurso(window));
    bRegisterC.grid(row=k+3, column=0, sticky='we', padx=10);
    bDeleteA = Button(window, text='Apagar aluno', bg='black', fg='white', font=('Arial', 16), command=lambda: deleteAluno(window));
    bDeleteA.grid(row=k+2, column=1, sticky='we', pady=20, padx=10);
    bDeleteC = Button(window, text='Apagar curso', bg='black', fg='white', font=('Arial', 16), command=lambda: deleteCurso(window));
    bDeleteC.grid(row=k+3, column=1, sticky='we', padx=10);
    window.mainloop();

def registerAluno(win): 
    win.destroy();
    window = Tk();
    window.geometry('1000x600+500+200');
    window.title('Banco Digital (Registro)');
    frame = Frame(bg='lightblue', bd=2, relief='groove');
    frame.pack(expand=True, fill='both');
    frame.grid_columnconfigure(0, weight=1);
    text = Label(frame, text='Adicione os dados para registrar', bg='lightblue', font=('Arial', 20, 'bold'));
    text.grid(row=0, pady= 40);
    tName = Text(frame, width=40, height=1);
    tName.grid(row=1, pady=10);
    tCurso = Text(frame, width=40, height=1);
    tCurso.grid(row=2, pady=10);
    bRegister = Button(frame, text='Registrar', bg='black', fg='white', font=('Arial', 16), command=lambda: dbAluno(window, tName.get('1.0', 'end-1c'), tCurso.get('1.0', 'end-1c')));
    bRegister.grid(row=3, pady= 20);
    bBack = Button(frame, text='Voltar', bg='black', fg='white', font=('Arial', 10), command=lambda: menu(window))
    bBack.grid(row=4);
    window.mainloop();

def registerCurso(win): 
    win.destroy();
    window = Tk();
    window.geometry('1000x600+500+200');
    window.title('Banco Digital (Registro)');
    frame = Frame(bg='lightblue', bd=2, relief='groove');
    frame.pack(expand=True, fill='both');
    frame.grid_columnconfigure(0, weight=1);
    text = Label(frame, text='Adicione os dados para registrar', bg='lightblue', font=('Arial', 20, 'bold'));
    text.grid(row=0, pady= 40);
    tName = Text(frame, width=40, height=1);
    tName.grid(row=1, pady=10);
    tLength = Text(frame, width=40, height=1);
    tLength.grid(row=2, pady=10);
    bRegister = Button(frame, text='Registrar', bg='black', fg='white', font=('Arial', 16), command=lambda: dbCurso(window, tName.get('1.0', 'end-1c'), tLength.get('1.0', 'end-1c')));
    bRegister.grid(row=3, pady= 20);
    bBack = Button(frame, text='Voltar', bg='black', fg='white', font=('Arial', 10), command=lambda: menu(window))
    bBack.grid(row=4);
    window.mainloop();

def deleteCurso(win): 
    win.destroy();
    window = Tk();
    window.geometry('1000x600+500+200');
    window.title('Banco Digital (Registro)');
    frame = Frame(bg='lightblue', bd=2, relief='groove');
    frame.pack(expand=True, fill='both');
    frame.grid_columnconfigure(0, weight=1);
    text = Label(frame, text='Adicione o nome do curso que deseja apagar', bg='lightblue', font=('Arial', 20, 'bold'));
    text.grid(row=0, pady= 40);
    warning = Label(frame, text='Aviso: apagar o curso, apagará todos os alunos associados à ele!', bg='lightblue', font=('Arial', 14, 'bold'), fg='red');
    warning.grid(row=1, pady= 5);
    tName = Text(frame, width=40, height=1);
    tName.grid(row=2);
    bDelete = Button(frame, text='Deletar', bg='black', fg='white', font=('Arial', 16), command=lambda: dbCursoDelete(window, tName.get('1.0', 'end-1c')));
    bDelete.grid(row=3, pady= 20);
    bBack = Button(frame, text='Voltar', bg='black', fg='white', font=('Arial', 10), command=lambda: menu(window))
    bBack.grid(row=4);
    window.mainloop();

def deleteAluno(win): 
    win.destroy();
    window = Tk();
    window.geometry('1000x600+500+200');
    window.title('Banco Digital (Apagar Aluno)');
    frame = Frame(bg='lightblue', bd=2, relief='groove');
    frame.pack(expand=True, fill='both');
    frame.grid_columnconfigure(0, weight=1);
    text = Label(frame, text='Adicione a matrícula do aluno que deseja apagar', bg='lightblue', font=('Arial', 20, 'bold'));
    text.grid(row=0, pady= 40);
    tName = Text(frame, width=40, height=1);
    tName.grid(row=2);
    bDelete = Button(frame, text='Deletar', bg='black', fg='white', font=('Arial', 16), command=lambda: dbAlunoDelete(window, tName.get('1.0', 'end-1c')));
    bDelete.grid(row=3, pady= 20);
    bBack = Button(frame, text='Voltar', bg='black', fg='white', font=('Arial', 10), command=lambda: menu(window))
    bBack.grid(row=4);
    window.mainloop();

def dbAluno(win, nome_, curso_):
    if (nome_) and (str(curso_)):
        if (session.query(Curso).filter_by(nome=str(curso_).upper()).first()):
            aluno = Aluno(nome=str(nome_).title(), curso=str(curso_).upper());
            session.add(aluno);
            session.commit();
            messagebox.showinfo('Aviso', f'Aluno: {nome_}, registrado com sucesso!');
            menu(win);
        else:
            messagebox.showerror('Aviso', 'Curso não encontrado');
    else:
        messagebox.showerror('Aviso', 'Por favor, preencha todos os campos!');

def dbCurso(win, nome_, qtde_sem_):
    if (str(nome_)) and (int(qtde_sem_)):
        curso = Curso(nome= str(nome_).upper(), qtde_sem=qtde_sem_);
        session.add(curso);
        session.commit();
        messagebox.showinfo('Aviso', f'Curso: {nome_}, registrado com sucesso!')
        menu(win);
    else:
        messagebox.showerror('Aviso', 'Por favor, preencha todos os campos!');

def dbCursoDelete(win, curso_):
    if (session.query(Curso).filter_by(nome=str(curso_).upper()).first()):
        for i in session.query(Aluno).filter_by(curso=curso_):
            session.delete(i);
        session.delete(session.query(Curso).filter_by(nome=curso_).first());
        session.commit();
        messagebox.showinfo('Aviso', f'Curso: {curso_}, apagado com sucesso!');
        menu(win);
    else:
        messagebox.showerror('Aviso', 'Por favor, preencha todos os campos!');

def dbAlunoDelete(win, id_):
    if (session.query(Aluno).filter_by(id=id_).first()):
        messagebox.showinfo('Aviso', f'Aluno: {session.query(Aluno).filter_by(id=id_).first().nome}, apagado com sucesso!');
        session.delete(session.query(Aluno).filter_by(id=id_).first());
        session.commit();
        menu(win);
    else:
        messagebox.showerror('Aviso', 'Por favor, preencha todos os campos!');


menu(window)

