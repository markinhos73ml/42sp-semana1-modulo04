# Guia rápido:

## Cria o ambiente
python3 -m venv virtual_env 
### ambiente criado no repositorio: /nfs/homes/{usuario}

### Comando para iniciar o ambiente virtual:

source virtual_env/bin/activate # Ativa (Linux)

virtual_env\Scripts\activate.bat # Ativa (Windows)

#### caso a maquina virtual esteja na pasta do seu usuario, basta usar o '~/' como path, ao invés de retornar até a pasta do usuario ex: source ~/virtual_env/bin/activate # Ativa (Linux)


## Evento ex03
python3  
from operation import Operation
t = Operation(11_222_00, 'ATM deposit')
t
<!-- Operation(cents=1122200, operation_type='credit', description='ATM deposit') -->
print(t)
<!-- [+] R$ 11.222,00 (ATM deposit) -->


## Evento ex04
python3 ex04/read_file.py ./unknown_file.txt
<!-- Erro: Arquivo não encontrado. -->

python3 ex04/read_file.py /bin/
<!-- Erro: O argumento enviado é um diretório. -->

# cria um arquivo e remove permissões de acesso:
touch ex04/forbidden.txt && chmod 000 ex04/forbidden.txt

python3 ex04/read_file.py ex04/forbidden.txt
<!-- Erro inesperado: PermissionError -->

# cria um arquivo com codificação inválida
echo '\x80abc' > ex04/invalid.txt

python3 ex04/read_file.py ex04/invalid.txt
<!-- Erro inesperado: UnicodeDecodeError -->


## Evento ex05
pytest ex05/test_calculator.py


## Evento ex06
pytest ex06/test_password_validator.py