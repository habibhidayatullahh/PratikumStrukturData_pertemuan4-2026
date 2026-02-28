import tabulate
import Kurs as krs
import Konverter as kvt 

print("=== KONVERTER MATA UANG ===")
print(tabulate.tabulate(krs.kurs.items(), headers=['Kode', 'Kurs'], tablefmt="pretty"))

kvt.convert()