print ( "Hallo beim Temperatur-Converter" )
fahrenheit = input ( "Bitte gib eine Temperatur in Fahrenheit aus: " )
print ( "Du hast" + fahrenheit + "Fahrenheit eingegeben." )
fahrenheitZahl = float ( fahrenheit )
celsius = (fahrenheitZahl - 32) * 5 / 9
celsiusText = str ( celsius )

print ( fahrenheit + "Fahrenheit sind" + celsiusText + "Celcius" )

# nächste Aufgabe ist celsius in Fahrenheit
