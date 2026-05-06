## Testes de API com Flask e Postman

##  Descrição

Este projeto foi desenvolvido com o objetivo de aplicar conceitos de **testes de software**, incluindo testes funcionais, exploratórios, de regressão e não funcionais.

A API foi construída utilizando **Python + Flask** e os testes foram realizados com o **Postman**.

---

##  Tecnologias utilizadas

* Python
* Flask
* Postman

---

##  Como executar o projeto

1. Instale o Flask:

```
pip install flask
```

2. Execute o projeto:

```
python app.py
```

3. A API estará disponível em:

```
http://127.0.0.1:5000
```

---

##  Endpoints da API

###  Calculadora

* `POST /calculadora`

Exemplo de JSON:

```
{
  "operacao": "divisao",
  "a": 10,
  "b": 2
}
```

---

###  Usuários

* `POST /usuarios`

Exemplo:

```
{
  "nome": "Carol",
  "email": "carol@email.com"
}
```

---

###  Produtos (Loja de Heróis)

* `GET /produtos` → lista todos
* `GET /produtos?categoria=vestuario` → filtra por categoria

---

###  Status

* `GET /status`

---

##  Testes realizados

### ✔ Teste Funcional

* Divisão válida → Status 200
* Divisão por zero → Status 400
* Multiplicação → Status 200

**Análise:**
A API retornou resultados corretos, com status codes adequados e mensagens de erro claras.

---

### ✔ Teste Exploratório

* Envio de JSON inválido → Status 400
* Método DELETE não permitido → Status 405

**Análise:**
A API tratou corretamente erros e retornou mensagens compreensíveis.

---

### ✔ Teste de Regressão

* Listagem de produtos
* Filtro por categoria (vestuário)

**Análise:**
As funcionalidades funcionaram corretamente e não houve quebra no sistema.

---

### ✔ Teste Não Funcional

* Testes repetidos no endpoint `/status`

**Análise:**
A API apresentou respostas rápidas e consistentes, sem falhas.

---

##  Conclusão

A API apresentou bom funcionamento geral, atendendo aos requisitos propostos.
Os testes demonstraram que o sistema é estável, possui tratamento de erros adequado e mantém consistência nas respostas.

---

## 👩‍💻 Autora

Caroline Holanda
