import network
import socket
import machine
import time
import dht
import json
from machine import Pin, ADC

# ==========================================
# WIFI ACCESS POINT
# ==========================================

SSID = "Smart_Water_System"
PASSWORD = "12345678"

ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid=SSID, password=PASSWORD)

while not ap.active():
    time.sleep(0.5)

print("WiFi Started")
print("Connect:", SSID)
print("Password:", PASSWORD)
print("Dashboard: http://192.168.4.1")

# ==========================================
# SENSOR PINS
# ==========================================

dht_sensor = dht.DHT11(Pin(2))
soil_sensor = ADC(Pin(26))

flow_pin = Pin(16, Pin.IN, Pin.PULL_UP)

# ==========================================
# RELAY PINS
# ==========================================

relay_valve = Pin(17, Pin.OUT)
relay_motor = Pin(18, Pin.OUT)

# Existing relay settings
VALVE_ON = 0
VALVE_OFF = 1

MOTOR_ACTIVE_LOW = False

if MOTOR_ACTIVE_LOW:
    MOTOR_ON = 1
    MOTOR_OFF = 0
else:
    MOTOR_ON = 0
    MOTOR_OFF = 1

relay_valve.value(VALVE_OFF)
relay_motor.value(MOTOR_OFF)

valve_status = False
motor_status = False

# ==========================================
# SOIL CALIBRATION
# ==========================================

SOIL_DRY_RAW = 52000
SOIL_WET_RAW = 22000

SOIL_DRY_LIMIT = 35
SOIL_WET_LIMIT = 60

soil_value = 0
soil_raw = 0
soil_state = "UNKNOWN"

watering_auto = False

# ==========================================
# DHT VARIABLES
# ==========================================

temperature = 0
humidity = 0

# ==========================================
# FLOW SENSOR
# ==========================================

flow_pulses = 0
total_liters = 0
flow_rate = 0

PULSES_PER_LITER = 450

last_flow_time = time.ticks_ms()
last_pulse_snapshot = 0

def flow_callback(pin):
    global flow_pulses
    flow_pulses += 1

flow_pin.irq(
    trigger=Pin.IRQ_RISING,
    handler=flow_callback
)

# ==========================================
# EXCEL / CSV FILE
# ==========================================

FILE_NAME = "water_data.csv"

try:
    with open(FILE_NAME, "r") as f:
        pass

except:
    with open(FILE_NAME, "w") as f:
        f.write(
            "Humidity,Temperature,Soil Status,Relay Condition\n"
        )

print("Excel File Ready")

def save_excel_data():

    global humidity
    global temperature

    # Record actual relay states
    if valve_status and motor_status:
        relay_condition = "Solenoid Valve ON, Motor ON"

    elif not valve_status and not motor_status:
        relay_condition = "Solenoid Valve OFF, Motor OFF"

    elif valve_status and not motor_status:
        relay_condition = "Solenoid Valve ON, Motor OFF"

    else:
        relay_condition = "Solenoid Valve OFF, Motor ON"

    try:
        with open(FILE_NAME, "a") as f:

            f.write(
                str(humidity) + "," +
                str(temperature) + "," +
                str(soil_state) + "," +
                '"' + relay_condition + '"' +
                "\n"
            )

        print("Excel Data Saved:", relay_condition)

    except Exception as e:
        print("Excel Save Error:", e)

# ==========================================
# RELAY SEQUENCE
# ==========================================

sequence_step = 0
sequence_start = 0

def start_relay_sequence(state):

    global watering_auto
    global sequence_step
    global sequence_start
    global valve_status
    global motor_status

    watering_auto = state
    sequence_start = time.ticks_ms()

    if state:

        # DRY: First Solenoid Valve ON
        relay_valve.value(VALVE_ON)
        valve_status = True

        print("SOIL DRY")
        print("SOLENOID VALVE ON")
        print("MOTOR WILL ON AFTER 2 SECONDS")

        sequence_step = 1

    else:

        # WET: First Motor OFF
        relay_motor.value(MOTOR_OFF)
        motor_status = False

        print("SOIL WET")
        print("MOTOR OFF")
        print("SOLENOID VALVE WILL OFF AFTER 2 SECONDS")

        sequence_step = 2

def update_relay_sequence():

    global sequence_step
    global valve_status
    global motor_status

    if sequence_step == 0:
        return

    elapsed = time.ticks_diff(
        time.ticks_ms(),
        sequence_start
    )

    if elapsed >= 2000:

        if sequence_step == 1:

            # DRY: Motor ON
            relay_motor.value(MOTOR_ON)
            motor_status = True

            print("MOTOR ON")

        elif sequence_step == 2:

            # WET: Solenoid Valve OFF
            relay_valve.value(VALVE_OFF)
            valve_status = False

            print("SOLENOID VALVE OFF")

        sequence_step = 0

# ==========================================
# SOIL MOISTURE SENSOR
# ==========================================

def read_soil_sensor():

    global soil_raw
    global soil_value
    global soil_state

    soil_raw = soil_sensor.read_u16()

    moisture = (
        (SOIL_DRY_RAW - soil_raw) * 100
        / (SOIL_DRY_RAW - SOIL_WET_RAW)
    )

    soil_value = int(max(0, min(100, moisture)))

    if soil_value <= SOIL_DRY_LIMIT:

        soil_state = "DRY"

    elif soil_value >= SOIL_WET_LIMIT:

        soil_state = "WET"

    elif soil_state == "UNKNOWN":

        soil_state = "WET"

    desired_state = (soil_state == "DRY")

    if desired_state != watering_auto:

        start_relay_sequence(desired_state)

    print(
        "Soil:",
        soil_value,
        "%",
        "| Status:",
        soil_state
    )

# ==========================================
# DHT11 SENSOR
# ==========================================

def read_dht():

    global temperature
    global humidity

    try:

        dht_sensor.measure()

        temperature = dht_sensor.temperature()
        humidity = dht_sensor.humidity()

    except Exception as e:

        print("DHT11 Error:", e)

# ==========================================
# FLOW SENSOR CALCULATION
# ==========================================

def read_flow_sensor():

    global flow_pulses
    global total_liters
    global flow_rate
    global last_flow_time
    global last_pulse_snapshot

    current_time = time.ticks_ms()

    elapsed = time.ticks_diff(
        current_time,
        last_flow_time
    )

    if elapsed >= 1000:

        irq_state = machine.disable_irq()
        current_pulses = flow_pulses
        machine.enable_irq(irq_state)

        new_pulses = current_pulses - last_pulse_snapshot

        total_liters = current_pulses / PULSES_PER_LITER

        flow_rate = (
            new_pulses * 60000
            / PULSES_PER_LITER
            / elapsed
        )

        last_pulse_snapshot = current_pulses
        last_flow_time = current_time

# ==========================================
# WEB DASHBOARD
# ==========================================

HTML = """
<!DOCTYPE html>
<html>
<head>

<title>Smart Water Management</title>

<meta name="viewport" content="width=device-width, initial-scale=1">

<style>

body {
    font-family: Arial;
    background: #eef3f8;
    text-align: center;
    margin: 0;
}

h2 {
    background: #0879bd;
    color: white;
    padding: 18px;
    margin: 0;
}

.container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(145px, 1fr));
    gap: 12px;
    padding: 15px;
}

.card {
    background: white;
    padding: 20px 10px;
    border-radius: 12px;
    box-shadow: 0 2px 8px #ccc;
}

.value {
    font-size: 25px;
    color: #0879bd;
    font-weight: bold;
}

.status {
    font-size: 18px;
    font-weight: bold;
}

.download {
    display: inline-block;
    background: #168447;
    color: white;
    padding: 14px 22px;
    margin: 15px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
}

.footer {
    padding: 15px;
    color: #555;
}

</style>
</head>

<body>

<h2>SMART WATER MANAGEMENT SYSTEM</h2>

<div class="container">

<div class="card">
<h3>Temperature</h3>
<div class="value" id="temp">--</div>
</div>

<div class="card">
<h3>Humidity</h3>
<div class="value" id="hum">--</div>
</div>

<div class="card">
<h3>Soil Moisture</h3>
<div class="value" id="soil">--</div>
</div>

<div class="card">
<h3>Soil Status</h3>
<div class="status" id="soilstatus">--</div>
</div>

<div class="card">
<h3>Flow Rate</h3>
<div class="value" id="flow">--</div>
</div>

<div class="card">
<h3>Total Water</h3>
<div class="value" id="total">--</div>
</div>

<div class="card">
<h3>Solenoid Valve</h3>
<div class="status" id="valve">--</div>
</div>

<div class="card">
<h3>Motor</h3>
<div class="status" id="motor">--</div>
</div>

</div>

<a class="download" href="/download">
DOWNLOAD EXCEL DATA
</a>

<div class="footer">
Smart Water Management System | Raspberry Pi Pico W
</div>

<script>

async function updateData() {

    try {

        let response = await fetch('/data');
        let data = await response.json();

        document.getElementById('temp').innerHTML =
            data.temperature + ' &deg;C';

        document.getElementById('hum').innerHTML =
            data.humidity + ' %';

        document.getElementById('soil').innerHTML =
            data.soil + ' %';

        document.getElementById('soilstatus').innerHTML =
            data.soil_state;

        document.getElementById('flow').innerHTML =
            data.flow + ' L/min';

        document.getElementById('total').innerHTML =
            data.total + ' L';

        document.getElementById('valve').innerHTML =
            data.valve ? 'ON' : 'OFF';

        document.getElementById('motor').innerHTML =
            data.motor ? 'ON' : 'OFF';

    } catch(error) {

        console.log(error);

    }
}

setInterval(updateData, 1000);
updateData();

</script>

</body>
</html>
"""

# ==========================================
# WEB SERVER
# ==========================================

address = socket.getaddrinfo(
    "0.0.0.0",
    80
)[0][-1]

server = socket.socket()

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

server.bind(address)
server.listen(2)
server.settimeout(0.1)

print("Web Server Started")

def handle_client(client):

    try:

        request = client.recv(1024).decode()

        if "GET /download" in request:

            with open(FILE_NAME, "r") as f:
                csv_data = f.read()

            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/csv\r\n"
                "Content-Disposition: attachment; filename=Water_Data.csv\r\n"
                "Connection: close\r\n\r\n"
                + csv_data
            )

        elif "GET /data" in request:

            data = {
                "temperature": temperature,
                "humidity": humidity,
                "soil": soil_value,
                "soil_state": soil_state,
                "flow": round(flow_rate, 2),
                "total": round(total_liters, 2),
                "valve": valve_status,
                "motor": motor_status
            }

            body = json.dumps(data)

            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: application/json\r\n"
                "Connection: close\r\n\r\n"
                + body
            )

        else:

            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html\r\n"
                "Connection: close\r\n\r\n"
                + HTML
            )

        client.send(response.encode())

    except Exception as e:

        print("Client Error:", e)

    finally:

        client.close()

# ==========================================
# MAIN PROGRAM
# ==========================================

last_dht_read = time.ticks_ms()
last_soil_read = time.ticks_ms()
last_excel_save = time.ticks_ms()

print("Smart Water Management System Started")

while True:

    current_time = time.ticks_ms()

    # Soil reading every 1 second
    if time.ticks_diff(
        current_time,
        last_soil_read
    ) >= 1000:

        read_soil_sensor()
        last_soil_read = current_time

    # DHT11 reading every 2 seconds
    if time.ticks_diff(
        current_time,
        last_dht_read
    ) >= 2000:

        read_dht()
        last_dht_read = current_time

    # Flow sensor
    read_flow_sensor()

    # Relay sequence
    update_relay_sequence()

    # Excel logging every 5 seconds
    if time.ticks_diff(
        current_time,
        last_excel_save
    ) >= 5000:

        save_excel_data()
        last_excel_save = current_time

    # Web server
    try:

        client, addr = server.accept()
        handle_client(client)

    except OSError:

        pass

    time.sleep_ms(20)
