# Type Hints, Annotations e Pydantic

## ***Tipagem dinâmica***

A tipagem é verificada **em tempo de execução**.

A variável pode mudar de tipo livremente.

Linguagens: Python, Javascript, Ruby…

```python
x = 10       # int
x = 'Python' # agora é str
```

Vantagens:

- flexível
- rápido de escrever

Desvantagens:

- erros aparecem *somente* em runtime
- mais difícil dar manutenção em projetos grandes

---

## ***Tipagem estática***

A tipagem é verificada **antes da execução** (na compilação).

Variáveis têm **tipos fixos**, e o compilador detecta inconsistências antes de rodar o código.

Linguagens: Java, C#, Pascal…

```java
int x = 10;
x = "Python"; // erro na hora de compilar
```

Vantagens:

- menos erros em produção
- melhor previsibilidade e manutenção
- ferramentas conseguem inferir e otimizar melhor

Desvantagens:

- mais verboso
- exige declarar tudo antes

---

## ***Tipagem gradual***

É o meio-termo: você **pode** declarar tipos, mas **não é obrigatório**.

A linguagem continua dinâmica, mas *permite* adicionar tipos para ganhar segurança.

Python é uma linguagem de tipagem dinâmica com suporte a tipagem gradual.

```python
def soma(a: int, b: int) -> int:
    return a + b

soma(10, 20)       # OK -> 30
soma("10", "20")   # NÃO dá erro: retorna "1020" (concatena strings)
                   # Só mypy/pyright/IDE avisam -> bug silencioso que os type hints ajudam a pegar
```

---

## ***Type Hints e Annotations no Python***

São *anotações de tipo* opcionais, adicionadas ao código para indicar o tipo dos dados.

O **interpretador do Python ignora** os type hints: eles não mudam o comportamento da linguagem.

**Mas** bibliotecas como **FastAPI e Pydantic leem os type hints em runtime** e usam essa informação para validar e converter dados. É isso que faz o FastAPI funcionar.

São usadas por:

- ferramentas de análise (mypy, pyright) → antes de rodar
- IDEs (VS Code, PyCharm) → autocomplete e avisos
- frameworks (FastAPI, Pydantic) → em runtime, para validar/converter
- documentação automática (Swagger em `/docs`)

---

### Por que usar type hints?

- Reduz erros antes de rodar o código
- Melhora autocomplete da IDE
- Documenta melhor seu código
- Ferramentas detectam inconsistências
- **FastAPI e Pydantic dependem disso**

Exemplos de uso e tipos:

```python
from dataclasses import dataclass

# funções
def saudacao(name: str) -> str:
    return f"Olá, {name}"

# variáveis
idade: int = 25
precos: list[float] = [10.5, 20.3]

# dataclasses
# Sem o @dataclass, a classe NÃO ganha __init__ e User(name=..., age=...) dá erro
@dataclass
class User:
    name: str
    age: int

u = User(name="Felipe", age=30)
```

---

### Tipos de coleções e opcionais (estilo moderno, Python 3.10+)

Não precisa importar nada do `typing` para isso:

```python
# Variáveis com type hints
nome: str = "Felipe"
idade: int = 30
altura: float = 1.75
ativo: bool = True

# Coleções tipadas
numeros: list[int] = [1, 2, 3, 4, 5]
usuario: dict[str, str] = {"nome": "Felipe", "email": "felipe@pycode.br"}
tags: set[str] = {"python", "fastapi"}
ponto: tuple[int, int] = (10, 20)

# Função com type hints completos
def criar_usuario(
    nome: str,
    idade: int,
    email: str | None = None,       # str ou None
) -> dict[str, str | int]:          # valores podem ser str ou int
    """Cria um dicionário com dados do usuário"""
    usuario: dict[str, str | int] = {
        "nome": nome,
        "idade": idade,
    }
    if email:
        usuario["email"] = email
    return usuario
```

**Estilo antigo** (vai aparecer em código legado, cursos e internet; significa a mesma coisa):

| Antigo (`from typing import ...`) | Moderno       |
|-----------------------------------|---------------|
| `List[int]`                       | `list[int]`   |
| `Dict[str, int]`                  | `dict[str, int]` |
| `Set[str]` / `Tuple[int, int]`    | `set[str]` / `tuple[int, int]` |
| `Optional[str]`                   | `str \| None` |
| `Union[int, str]`                 | `int \| str`  |

O que ainda se importa do `typing`:

```python
from typing import (
    Annotated,  # tipo + metadados (muito usado no FastAPI)
    Any,        # qualquer tipo
    Callable,   # funções
    Literal,    # valores específicos: Literal["admin", "user"]
    TypeVar,    # tipos genéricos
)
```

---

### `Optional` ≠ opcional (pegadinha)

`str | None` significa "aceita None", **não** "pode omitir".
Quem torna o campo opcional é o **valor default**.

```python
from pydantic import BaseModel

class X(BaseModel):
    a: str | None          # OBRIGATÓRIO (precisa enviar, mas pode ser null)
    b: str | None = None   # opcional (se não enviar, vira None)
    c: str = "padrão"      # opcional (se não enviar, vira "padrão")
```

---

### `Annotated`

`Annotated[tipo, metadados]` → o tipo continua o mesmo; o resto é informação extra
que ferramentas (como o FastAPI) leem.

É o **jeito moderno e recomendado** de declarar validações e dependências no FastAPI.

```python
from typing import Annotated
from fastapi import FastAPI, Path, Query

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(
    item_id: Annotated[int, Path(gt=0)],                    # int maior que 0
    q: Annotated[str | None, Query(max_length=50)] = None,  # str opcional, até 50 chars
):
    return {"item_id": item_id, "q": q}
```

---

## ***Pydantic***

### O que é?

Pydantic é uma biblioteca Python que:

- valida dados automaticamente (em runtime)
- converte tipos
- cria modelos estruturados usando **type hints**
- é extremamente usada no **FastAPI** (que já instala o Pydantic junto)

### Para que serve?

1. Validar dados de entrada (de APIs, formulários, JSON, etc.)
2. Converter tipos automaticamente (str → int, str → datetime…)
3. Garantir que sua aplicação receba dados consistentes
4. Criar schemas para documentação (OpenAPI/Swagger)

### FastAPI usa type hints e Pydantic para:

1. **Validação automática** de requisições (em runtime → erro 422 se inválido)
2. **Documentação automática** (Swagger/OpenAPI em `/docs`)
3. **Serialização/Deserialização** de dados (JSON ↔ objetos Python)
4. **Autocompletion** no IDE
5. **Filtrar a resposta** com `response_model` (ex.: nunca devolver a senha)

> Detecção de erros **antes** do runtime é papel da IDE e do mypy/pyright, não do Pydantic.

### Instalação

```bash
# com uv (o fastapi[standard] já traz o pydantic, então normalmente nem precisa)
uv add pydantic

# EmailStr precisa do email-validator (o fastapi[standard] já inclui)
uv add "pydantic[email]"
```

### Exemplos de uso

```python
# Conversões automáticas
from pydantic import BaseModel

# Parecido com um type/interface do TypeScript,
# MAS o TS some em runtime, e o Pydantic valida de verdade em runtime
class User(BaseModel):
    name: str
    age: int
    email: str

u = User(name="Felipe", age="30", email="f@pycode.com")
print(u.age)           # 30 (foi convertido de str para int)
print(u.model_dump())  # {'name': 'Felipe', 'age': 30, 'email': 'f@pycode.com'} (antigo: .dict())
```

```python
# Validação automática
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    email: EmailStr

User(email="email_invalido")  # Levanta ValidationError
```

```python
# Defaults e opcionais
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str                      # obrigatório
    preco: float = 0.0             # opcional, default 0.0
    descricao: str | None = None   # opcional, default None
```

```python
# Validações com Field
from pydantic import BaseModel, Field

class Produto(BaseModel):
    nome: str = Field(min_length=3, max_length=50)
    preco: float = Field(gt=0)            # maior que 0
    estoque: int = Field(default=0, ge=0) # maior ou igual a 0
```

### Exemplo com herança (padrão Base → Create / Update / Response)

```python
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr

# Modelo base: campos comuns
class PessoaBase(BaseModel):
    nome: str
    email: EmailStr
    telefone: str | None = None

# Modelo para criação (POST): sem ID, com senha
class PessoaCreate(PessoaBase):
    senha: str

# Modelo para atualização parcial (PATCH): tudo opcional
class PessoaUpdate(BaseModel):
    nome: str | None = None
    email: EmailStr | None = None
    telefone: str | None = None

# Modelo completo (com ID e timestamps)
class Pessoa(PessoaBase):
    id: int
    criado_em: datetime
    atualizado_em: datetime | None = None

# Modelo para resposta: SEM senha
# Usado como response_model na rota, o FastAPI filtra a saída e a senha nunca vaza
class PessoaResponse(PessoaBase):
    id: int
    criado_em: datetime

    # Permite criar o schema a partir de objetos do ORM (SQLAlchemy)
    # (antigo, Pydantic v1: class Config: orm_mode = True)
    model_config = ConfigDict(from_attributes=True)
```
