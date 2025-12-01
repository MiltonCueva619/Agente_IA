from rasa_sdk import Action
from rasa_sdk.events import SlotSet
import yaml
import os

class Knowledge:
    def __init__(self):
        path = os.path.join(os.path.dirname(__file__), "..", "knowledge.yml")
        with open(path, "r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f)

    def jugador(self, nombre):
        return self.data["jugadores"].get(nombre, "No tengo información de ese jugador.")

    def equipo(self, nombre):
        return self.data["equipos"].get(nombre, "No tengo información de ese equipo.")

    def mundial(self, anio):
        return self.data["mundiales"].get(anio, "No tengo información sobre el mundial de ese año.")

    def partido(self, texto_entero):
        texto = texto_entero.lower()
        for key, value in self.data["partidos_historicos"].items():
            key_lower = key.lower()
            if all(palabra in texto for palabra in key_lower.split()):
                return value
        return "No tengo información de ese partido histórico."

knowledge = Knowledge()

class ActionInfoJugador(Action):
    def name(self):
        return "action_info_jugador"

    def run(self, dispatcher, tracker, domain):
        jugador = tracker.get_slot("jugador")
        respuesta = knowledge.jugador(jugador)
        dispatcher.utter_message(text=respuesta)
        return []

class ActionInfoEquipo(Action):
    def name(self):
        return "action_info_equipo"

    def run(self, dispatcher, tracker, domain):
        equipo = tracker.get_slot("equipo")
        respuesta = knowledge.equipo(equipo)
        dispatcher.utter_message(text=respuesta)
        return []

class ActionInfoMundial(Action):
    def name(self):
        return "action_info_mundial"

    def run(self, dispatcher, tracker, domain):
        anio = tracker.get_slot("anio")
        respuesta = knowledge.mundial(anio)
        dispatcher.utter_message(text=respuesta)
        return []

class ActionPartidoHistorico(Action):
    def name(self):
        return "action_partido_historico"

    def run(self, dispatcher, tracker, domain):
        texto = tracker.latest_message.get("text")
        respuesta = knowledge.partido(texto)
        dispatcher.utter_message(text=respuesta)
        return []
