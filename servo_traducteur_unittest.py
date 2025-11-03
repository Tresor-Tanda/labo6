# Vous ne devriez pas modifier ou soumettre ce fichier

import unittest
from traducteur_servo import traduit

class TestServoTranslator(unittest.TestCase):
	def setUp(self):
		self._MIN = 1638
		self._MAX = 8192
			
	def tester_limites(self):
		"""Vérifier que la sortie se situe dans les limites du servo"""
		for i in range(-20, 200, 1):
			self.assertLessEqual(traduit(i), self._MAX,
						"La sortie est trop importante lorsque l'entrée est " + str(i) + " degrés")
			self.assertGreaterEqual(traduit(i), self._MIN,
						"La sortie est trop petite lorsque l'entrée est " + str(i) + " degrés")
	
	def test_début(self):
		"""Tester que la sortie est correcte lorsque l'entrée est à 0 degré"""
		self.assertAlmostEqual(traduit(0), self._MIN, delta=1,
						msg="La sortie n'est pas correcte lorsque l'entrée est à 0 degré")
	
	def test_milieu(self):
		"""Tester que la sortie est correcte lorsque l'entrée est à 90 degrés"""
		self.assertAlmostEqual(traduit(90), 4915, delta=1,
						msg="La sortie n'est pas correcte lorsque l'entrée est à 90 degrés")
		
	def test_fin(self):
		"""Tester que la sortie est correcte lorsque l'entrée est de 180 degrés"""
		self.assertAlmostEqual(traduit(180), self._MAX, delta=1,
						msg="La sortie n'est pas correcte lorsque l'entrée est à 180 degrés")

if __name__ == '__main__':
	unittest.main()