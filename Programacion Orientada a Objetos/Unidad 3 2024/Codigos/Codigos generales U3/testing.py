import unittest

class TestNumeros(unittest.TestCase):
    def test_in_float(self):
        self.assertEqual(1,1.0)
    def test_int_str(self):
        self.assertEqual(1,'1')
        
if __name__=='__main__':
    unittest.main()
    
"""Este código crea una subclase de TestCase, define: 
* un método test_int_float(), que invoca al método 
TestCase.assertEqual(1, 1.0). Este método podrá tener éxito 
si 1 == 1.0, o podrá fallar si 1 != 1.0. 
* Un método test_int_str(), que invoca al método 
TestCase.assertEqual(1,'1'). Este método tiene éxito si 
1=='1', o falla si 1 != '1'"""

"""Si se ejecuta este código, la función mainde unittestproducirá la siguiente salida: 
.F
======================================================================
FAIL: test_int_str(__main__.TestNumeros.test_int_str)
----------------------------------------------------------------------
Traceback(mostrecentcalllast):
File "c:\Users\Usuario\Documents\2024\POO\Unidad 3\codigo\ejemploTest.py", line 7, in test_int_str
self.assertEqual(1,'1')
AssertionError: 1 != '1'
----------------------------------------------------------------------
Ran2 testsin 0.001s
FAILED (failures=1)"""