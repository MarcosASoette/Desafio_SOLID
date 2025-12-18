# ✅ DEPOIS: Código refatorado com SOLID

from abc import ABC, abstractmethod
from typing import Protocol

# 1.  SINGLE RESPONSIBILITY PRINCIPLE (SRP)
# Cada classe tem uma única responsabilidade

class ValidadorEmail: 
    """Responsável apenas por validar emails"""
    def validar(self, email: str) -> bool:
        return "@" in email and "." in email. split("@")[1]


class Usuario:
    """Responsável apenas pela entidade Usuário"""
    def __init__(self, nome: str, email: str):
        self.nome = nome
        self.email = email


# 2. DEPENDENCY INVERSION PRINCIPLE (DIP)
# Depender de abstrações, não de implementações concretas

class RepositorioUsuario(ABC):
    """Interface abstrata para repositório"""
    @abstractmethod
    def salvar(self, usuario: Usuario) -> None:
        pass


class RepositorioUsuarioSQL(RepositorioUsuario):
    """Implementação concreta para banco SQL"""
    def salvar(self, usuario: Usuario) -> None:
        print(f"Salvando {usuario.nome} no banco SQL")


class RepositorioUsuarioNoSQL(RepositorioUsuario):
    """Implementação concreta para banco NoSQL"""
    def salvar(self, usuario:  Usuario) -> None:
        print(f"Salvando {usuario.nome} no MongoDB")


# 3. INTERFACE SEGREGATION PRINCIPLE (ISP)
# Clientes não devem depender de interfaces que não usam

class NotificadorEmail(ABC):
    @abstractmethod
    def notificar(self, email: str, mensagem: str) -> None:
        pass


class NotificadorSMS(ABC):
    @abstractmethod
    def notificar(self, telefone: str, mensagem: str) -> None:
        pass


class GerenciadorEmailConcreto(NotificadorEmail):
    def notificar(self, email:  str, mensagem: str) -> None:
        print(f"Email enviado para {email}: {mensagem}")


class GerenciadorSMSConcreto(NotificadorSMS):
    def notificar(self, telefone:  str, mensagem: str) -> None:
        print(f"SMS enviado para {telefone}:  {mensagem}")


# 4. OPEN/CLOSED PRINCIPLE (OCP)
# Aberto para extensão, fechado para modificação

class GeradorRelatorio(ABC):
    @abstractmethod
    def gerar(self, usuario: Usuario) -> str:
        pass


class RelatorioUsuario(GeradorRelatorio):
    def gerar(self, usuario: Usuario) -> str:
        return f"Relatório:  {usuario.nome} - {usuario.email}"


class RelatorioDetalhado(GeradorRelatorio):
    def gerar(self, usuario: Usuario) -> str:
        return f"Relatório Detalhado - Nome: {usuario.nome}, Email: {usuario.email}"


# Serviço que orquestra tudo
class ServicoUsuario:
    def __init__(
        self,
        validador:  ValidadorEmail,
        repositorio: RepositorioUsuario,
        notificador: NotificadorEmail,
        gerador_relatorio: GeradorRelatorio
    ):
        self.validador = validador
        self.repositorio = repositorio
        self. notificador = notificador
        self.gerador_relatorio = gerador_relatorio
    
    def criar_usuario(self, nome: str, email: str) -> Usuario:
        if not self.validador.validar(email):
            raise ValueError("Email inválido")
        
        usuario = Usuario(nome, email)
        self.repositorio. salvar(usuario)
        self.notificador.notificar(email, "Bem-vindo!")
        
        return usuario
    
    def obter_relatorio(self, usuario: Usuario) -> str:
        return self.gerador_relatorio.gerar(usuario)


# USO DO CÓDIGO
if __name__ == "__main__":
    # Injeção de dependências
    validador = ValidadorEmail()
    repositorio = RepositorioUsuarioSQL()
    notificador = GerenciadorEmailConcreto()
    gerador_relatorio = RelatorioUsuario()
    
    servico = ServicoUsuario(validador, repositorio, notificador, gerador_relatorio)
    
    # Criar usuário
    usuario = servico.criar_usuario("João Silva", "joao@email.com")
    
    # Gerar relatório
    relatorio = servico.obter_relatorio(usuario)
    print(relatorio)
    
    # Trocar implementação é fácil! 
    gerador_detalhado = RelatorioDetalhado()
    servico_detalhado = ServicoUsuario(validador, repositorio, notificador, gerador_detalhado)
    print(servico_detalhado. obter_relatorio(usuario))