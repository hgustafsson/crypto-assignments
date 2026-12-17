__version__ = "1.0"

from IPython import get_ipython
from IPython.display import display, Markdown, HTML
import hashlib, random, re, collections, itertools

try:
    from cryptography import x509
except:
    raise Exception("You need to install the python Crypto module using: pip install cryptography")

import hashlib

from sage.all import *

def sha(x):
    return int(hashlib.sha256(repr(x).encode()).hexdigest(),16)

def selection(salt, ID, lst):
    return lst[sha(ID + salt) % len(lst)]

class Exercise1():

    def _repr_markdown_(self):
        return fr"For the folloing exercise the user **{self.parent.ID}** should use $p = {self.p}$ stored in `e1.p`"
            
    def __init__(self, parent):
        self.parent = parent
        ID = parent.ID

        p = selection("e1_p", ID, [599, 751, 887, 1381, 1483, 1427, 1949])
        self.p = ZZ(p)


class Exercise2():

    def _repr_markdown_(self):
        return fr"The code `u, v = e2.send_to_Alice(A,t)` returns a ciphertext $(\vec u,v)$"

    
    def __init__(self, parent):
        self.parent = parent
        ID = parent.ID

        encrypted_file = """-----BEGIN PGP MESSAGE-----

        jA0ECQMIzwp5Myzjl+H+0nYBiof/Pu/LiVm9jbbMKvNYymNqW0DmDSMpsvUP3U8F
        uMyHcFIZPL8ya30aloKKuh1RpAcvULlsXpW4gOkjmS0zHzuDTqL79FymH9+AnGJ5
        Xl48Tw1e8rRKhz7yBRubjLMr767qVJ/aMJ731YNwu2+MAR/fkT3S
        =Ic1L
        -----END PGP MESSAGE-----"""
        with open("secret.gpg", "w") as f:
            f.write(encrypted_file)

    def send_to_Alice(self, A, t):
        R = A.base_ring()

        r = vector([R([3327, 2, 3327, 3327, 2, 0, 0, 3327, 0, 3327, 0, 3328, 2, 3328, 3328, 3327]),
                    R([1, 0, 0, 1, 1, 3327, 2, 1, 3328, 2, 3327, 0, 2, 1, 3327, 3327]),
                    R([0, 2, 1, 0, 2, 2, 2, 3327, 3328, 0, 3328, 2, 2, 2, 3327, 1])])
        e1 = vector([R([3328, 1, 1, 3327, 3327, 0, 3328, 3327, 3327, 3327, 1, 2, 1, 0, 2, 2]),
                     R([1, 1, 0, 3327, 0, 3327, 3327, 2, 2, 3328, 3327, 3328, 0, 2, 0, 0]),
                     R([0, 2, 3327, 2, 2, 0, 3327, 3328, 2, 3327, 3328, 1, 2, 0, 3328, 3328])])
        term2 = R([0, 1663, 0, 1662, 1665, 1662, 3327, 1665, 1664, 1664, 3328, 1666, 2, 1664, 3327, 1666])
        
        return (A.transpose() * r + e1, t.dot_product(r) + term2)


class Exercise3():

    def _repr_markdown_(self):
        return fr"For the folloing exercise the user **{self.parent.ID}** should use $N = {self.N}$ stored in `e3.N`"
            
    def __init__(self, parent):
        self.parent = parent
        ID = parent.ID

        N = selection("e3_N", ID, [183017, 332621, 656099, 331633, 338381, 121109, 468287, 698969, 487633, 136771, 47167, 353281, 201353, 491047, 410549, 17063, 92881, 471397, 76049, 245603])
        self.N = ZZ(N)




class Assignment3():    
    def __init__(self, ID):
        self.ID = ID

        self.exercise1 = Exercise1(self)
        self.exercise2 = Exercise2(self)
        self.exercise3 = Exercise3(self)

        display(HTML("""
        <style>
            .task {
                border: 2px solid red;
                padding: 1em 1em 0em 1em;
            }
            @media print {
                body {
                    zoom: 0.75;
                }
                pre {
                  white-space: pre-wrap;
                  overflow-wrap: anywhere;
                  word-break: break-word;
                }
            }
        </style>""" + f"Module version: {__version__}</br>User ID: <b>{ID}</b>"))
        


