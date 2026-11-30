import os, ssl, sys
import edge_tts.communicate as c
ca = '/root/.ccr/ca-bundle.crt'
if os.path.exists(ca):
    ctx = ssl.create_default_context(cafile=ca)
    c._SSL_CTX = ctx
    c.SSL_CTX = ctx
try:
    from edge_tts.util import main
except ImportError:
    from edge_tts.cli import main
sys.argv = ['edge-tts'] + sys.argv[1:]
main()
