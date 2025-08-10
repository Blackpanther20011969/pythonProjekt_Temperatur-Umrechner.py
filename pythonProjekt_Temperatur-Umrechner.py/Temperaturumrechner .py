import json
import datetime

def celsius_in_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_in_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

class Temperaturumrechnung:
    def __init__(self):
        self.zieleinheit = ""

    def start(self):
        while True:
            self.zieleinheit = ""

            print("\nWas möchten Sie tun?")
            print("1. Eine neue Temperaturumrechnung durchführen")
            print("2. Bisherige Daten analysieren")
            print("3. Programm beenden")

            auswahl = input("Bitte wählen Sie eine Option (1/2/3): ")

            if auswahl == "1":
                self.einheit = self.get_temperature_unit()
                self.wert = self.get_temperature_value()
                self.ergebnis = self.temp_umrechnen(self.einheit, self.wert)
                self.zeitstempel = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                self.datenkonstrukt()

            elif auswahl == "2":
                self.daten_analysieren()

            elif auswahl == "3":
                print("Programm beendet. Auf Wiedersehen!")
                break

            else:
                print("Ungültige Auswahl. Bitte versuchen Sie es erneut.")

    def get_temperature_unit(self):
        while True:
            einheit = input("Gib eine Ausgangstemperatureinheit ein (C, F, K): ").upper()
            if einheit in ["C", "F", "K"]:
                return einheit
            else:
                print("Ungültige Einheit. Bitte C, F oder K eingeben.")

    def get_temperature_value(self):
        while True:
            try:
                wert = float(input("Gib den Wert ein: "))
                return wert
            except ValueError:
                print("Bitte eine gültige Zahl eingeben.")

    def temp_umrechnen(self, einheit, wert):
        if einheit == "C":
            self.zieleinheit = input("In welche Einheit umrechnen? (F/K): ").upper()
            if self.zieleinheit == "F":
                return celsius_in_fahrenheit(wert)
            elif self.zieleinheit == "K":
                return wert + 273.15
        elif einheit == "F":
            self.zieleinheit = input("In welche Einheit umrechnen? (C/K): ").upper()
            if self.zieleinheit == "C":
                return fahrenheit_in_celsius(wert)
            elif self.zieleinheit == "K":
                return (wert - 32) * 5 / 9 + 273.15
        elif einheit == "K":
            self.zieleinheit = input("In welche Einheit umrechnen? (C/F): ").upper()
            if self.zieleinheit == "C":
                return wert - 273.15
            elif self.zieleinheit == "F":
                return (wert - 273.15) * 9 / 5 + 32
        else:
            raise ValueError("Ungültige Einheit für die Umrechnung")

    def daten_analysieren(self):
        try:
            with open("Temp_berechnung.json", "r") as datei:
                daten = json.load(datei)

            celsius_temperaturen = [eintrag["Ergebnis"] for eintrag in daten if eintrag["Einheit_von"] == "C"]
            fahrenheit_temperaturen = [eintrag["Ergebnis"] for eintrag in daten if eintrag["Einheit_von"] == "F"]
            kelvin_temperaturen = [eintrag["Ergebnis"] for eintrag in daten if eintrag["Einheit_von"] == "K"]

            if celsius_temperaturen:
                print(f"Durchschnittliche Celsius-Temperatur: {sum(celsius_temperaturen) / len(celsius_temperaturen):.2f}°C")
                print(f"Höchste Celsius-Temperatur: {max(celsius_temperaturen):.2f}°C")
                print(f"Niedrigste Celsius-Temperatur: {min(celsius_temperaturen):.2f}°C")

            if fahrenheit_temperaturen:
                print(f"Durchschnittliche Fahrenheit-Temperatur: {sum(fahrenheit_temperaturen) / len(fahrenheit_temperaturen):.2f}°F")
                print(f"Höchste Fahrenheit-Temperatur: {max(fahrenheit_temperaturen):.2f}°F")
                print(f"Niedrigste Fahrenheit-Temperatur: {min(fahrenheit_temperaturen):.2f}°F")

            if kelvin_temperaturen:
                print(f"Durchschnittliche Kelvin-Temperatur: {sum(kelvin_temperaturen) / len(kelvin_temperaturen):.2f}K")
                print(f"Höchste Kelvin-Temperatur: {max(kelvin_temperaturen):.2f}K")
                print(f"Niedrigste Kelvin-Temperatur: {min(kelvin_temperaturen):.2f}K")

        except FileNotFoundError:
            print("Keine Daten vorhanden zur Analyse.")
        except json.JSONDecodeError:
            print("Fehlerhafte JSON-Datei. Keine Analyse möglich.")

    def datenkonstrukt(self):
        self.infos = {
            "Zeitstempel": self.zeitstempel,
            "Einheit_von": self.einheit,
            "Wert": self.wert,
            "Ergebnis": self.ergebnis
        }

        try:
            with open("Temp_berechnung.json", "r") as datei:
                try:
                    daten = json.load(datei)
                except json.JSONDecodeError:
                    print("Fehler: Die Datei ist beschädigt oder enthält ungültiges JSON. Eine neue Datei wird erstellt.")
                    daten = []
        except FileNotFoundError:
            daten = []

        daten.append(self.infos)

        with open("Temp_berechnung.json", "w") as datei:
            json.dump(daten, datei, indent=4)

        print(f"Ergebnis: {self.ergebnis:.2f} {self.zieleinheit}")
        print("Daten wurden in 'Temp_berechnung.json' gespeichert")

if __name__ == "__main__":
    temperaturumrechnung = Temperaturumrechnung()
    temperaturumrechnung.start()
