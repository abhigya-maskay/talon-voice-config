# Foot pedal via keyboard bridge
# Listens for F17 (disable speech) and F18 (enable speech)
-

key(f17:down): speech.disable()
key(f18:down): speech.enable()
