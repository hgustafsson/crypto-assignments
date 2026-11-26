__version__ = "1.0"

from IPython import get_ipython
from IPython.display import display, Markdown, HTML
import hashlib, random, re, collections, itertools

try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
except:
    raise Exception("You need to install the python Crypto module using: pip install pycryptodome")

import hashlib

from sage.all import *

def sha(x):
    return int(hashlib.sha256(repr(x).encode()).hexdigest(),16)

def selection(salt, ID, lst):
    return lst[sha(ID + salt) % len(lst)]

class Exercise1():

    def _repr_markdown_(self):
        return fr"For the folloing exercise you should randomize the input yourself as described below."
     
    def shareDiffieHellmanParameters(self, p, g, A):
        F = GF(p)
        g = F(g)
        A = F(A)

        b = F.random_element()
        B = g**b
        s = A**b
        
        key = hashlib.sha256(str(s).encode()).digest()
        
        message = f"Secret message for User ID: {self.parent.ID}. You have completed the exercise!"
        
        cipher = AES.new(key, AES.MODE_ECB)
        self.ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
        
        return B
            
    def __init__(self, parent):
        self.parent = parent
        ID = parent.ID


class Exercise4():

    def _repr_markdown_(self):
        return fr"For the folloing exercise the user **{self.parent.ID}** should use $N = {self.N}$ and $e = {self.e}$ stored in `e4.N` and `e4.e`"

    
    def __init__(self, parent):
        self.parent = parent
        ID = parent.ID

        N, e = selection("e4_Ne", ID, [
            (1329613, 424713),
            (618187, 220163),
            (757117, 226607),
            (837787, 151971),
            (2461159, 877823),
            (66007, 14537),
            (109601, 43445),
            (274523, 42037)
            ])
        self.N = ZZ(N)
        self.e = ZZ(e)

class Assignment2():    
    def __init__(self, ID):
        self.ID = ID

        self.exercise1 = Exercise1(self)
        self.exercise4 = Exercise4(self)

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
        


