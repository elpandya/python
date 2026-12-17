import os
os.system('cls')

x = 200

def f ():
    print (x) 
f()

# memanipulasi global variabel dalam lokal (fungsi)
def g ():
    global x
    x = 100
g()
print (x)

# lokal scope
def h():
    y = 100
    print (y)
h()

# mebuat variabel global scope di dalam lokal
def a():
    global y
    y = 600
a ()
print (y)