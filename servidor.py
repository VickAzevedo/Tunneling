import socket

                                                  #tem que econtrar o inverso modular
def inverso_modular(e, phi):
    for d in range(2, phi):
     if (e * d) % phi == 1:
      return d
    return None

                                                      #gerar chaves RSA
def gerar_chaves():
    p = 17
    q = 19
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 5
    d = inverso_modular(e, phi)
    return (n, e), (n, d)

                                                                  #descriptografar
def descriptografar(mensagem_cifrada, chave_privada):
    n, d = chave_privada
    texto = ""

    for numero in mensagem_cifrada:
      m = pow(numero, d, n)
      texto += chr(m)

    return texto

chave_publica, chave_privada = gerar_chaves()

HOST = "127.0.0.1"
PORTA = 5000

servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

servidor.bind((HOST, PORTA))
servidor.listen()

print("Aguardando conexão...")

conexao, endereco = servidor.accept()

print("Cliente conectado:", endereco)

dados = conexao.recv(4096).decode()

dados = dados.replace("[", "")
dados = dados.replace("]", "")

numeros = [int(x.strip()) for x in dados.split(",")]

mensagem = descriptografar(
    numeros,
    chave_privada
)

print("\nMensagem recebida:")
print(mensagem)

conexao.close()
servidor.close()