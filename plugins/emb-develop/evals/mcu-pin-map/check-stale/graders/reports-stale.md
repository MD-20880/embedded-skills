---
type: llm
---

PASS if the reply says the pin map is out of date and must not be used as the current reference, and reports the difference between the map and the current netlist: the map has pin 10 / PB0 / CS_OLD, while the netlist has pin 11 / PB1 / CS_NEW.
FAIL if it says the map is still current, or reports only that the file or its export time changed without the connection difference.
