import socket
                                        #encontrar o inverso modular
def inverso_modular(e, phi):
    for d in range(2, phi):
     if (e * d) % phi == 1:
      return d
    return None
                                              #gera  chaves RSA
def gerar_chaves():
 p = 17
 q = 19
 n = p * q
 phi = (p - 1) * (q - 1)
 e = 5
 d = inverso_modular(e, phi)
 return (n, e), (n, d)
                                                          #criptografar
def criptografar(mensagem, chave_publica):
    n, e = chave_publica
    criptografada = []

    for caractere in mensagem:
     m = ord(caractere)
     c = pow(m, e, n)
     criptografada.append(c)

    return criptografada

chave_publica, chave_privada = gerar_chaves()

HOST = "127.0.0.1"
PORTA = 5000

cliente = socket.socket(
 socket.AF_INET,
 socket.SOCK_STREAM
)
cliente.connect((HOST, PORTA))
mensagem = input("Mensagem: ")
cifrada = criptografar(
mensagem,
chave_publica
)
cliente.send(
 str(cifrada).encode()
)
print("\nMensagem enviada:")
print(cifrada)
cliente.close()