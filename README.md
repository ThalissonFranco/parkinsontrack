# ParkinsonTrack

Projeto Final da disciplina Programação para Web II.

O ParkinsonTrack é uma API feita em Django e Django REST Framework para acompanhar sinais motores de pacientes com doença de Parkinson. O profissional de saúde cadastra seus pacientes e registra avaliações ao longo do tempo, dando notas de 0 a 4 para tremor, rigidez, bradicinesia e equilíbrio. Depois consegue ver o histórico de cada paciente e a média dos indicadores.

Os dados usados no projeto são fictícios, e a escala de 0 a 4 é só uma simplificação para fins didáticos.

## O que a API tem

- Login por token
- Cadastro de profissionais (feito pelo administrador)
- Cadastro de pacientes e avaliações, onde cada profissional vê apenas os seus pacientes
- Filtros de pacientes por nome e estágio, e de avaliações por paciente e período
- Histórico e resumo das avaliações de cada paciente

O banco tem três tabelas: Profissional, Paciente e Avaliacao. Um profissional tem vários pacientes e um paciente tem várias avaliações.

## Rodando o projeto

```
git clone https://github.com/ThalissonFranco/parkinsontrack.git
cd parkinsontrack
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

No Linux ou Mac, para ativar o venv use `source venv/bin/activate`.

Antes do `migrate`, copie o arquivo `.env.example` para `.env` e coloque uma SECRET_KEY nele. O `.env` não vai pro GitHub.

O admin fica em http://127.0.0.1:8000/admin/

## Endpoints

Todos começam com `/api/v1/`:

- `auth/token/` - gera o token
- `profissionais/`
- `pacientes/`
- `pacientes/{id}/avaliacoes/` - histórico do paciente
- `pacientes/{id}/resumo/` - média dos indicadores
- `avaliacoes/`

## Onde está publicado

A API está no Render: https://parkinsontrack.onrender.com

- Login dos profissionais: https://parkinsontrack.onrender.com/api-auth/login/
- Painel do administrador: https://parkinsontrack.onrender.com/admin/

Como está no plano gratuito, o primeiro acesso depois de um tempo parado pode demorar uns 50 segundos.

Feito por Thalisson Henrique Franco Cardoso.
