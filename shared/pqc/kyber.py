import oqs

def generate_keypair():

    kemalg = "Kyber768"

    with oqs.KeyEncapsulation(kemalg) as client:

        public_key = client.generate_keypair()

        secret_key = client.export_secret_key()

    return public_key, secret_key

def encapsulate(public_key):

    kemalg = "Kyber768"

    with oqs.KeyEncapsulation(kemalg) as server:

        ciphertext, shared_secret = server.encap_secret(public_key)

    return ciphertext, shared_secret